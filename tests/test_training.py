import pytest
import torch
from torch import nn

from aegis_nn.training import evaluate, train_epoch


def test_train_epoch_returns_sample_weighted_metrics():
    model = nn.Linear(2, 2)
    optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
    batches = [(torch.randn(3, 2), torch.tensor([0, 1, 0])), (torch.randn(1, 2), torch.tensor([1]))]
    metrics = train_epoch(model, batches, optimizer, nn.CrossEntropyLoss())
    assert metrics["samples"] == 4
    assert 0.0 <= metrics["accuracy"] <= 1.0
    assert metrics["loss"] > 0


def test_evaluate_does_not_change_model_parameters():
    model = nn.Linear(2, 2)
    before = [p.detach().clone() for p in model.parameters()]
    metrics = evaluate(model, [(torch.randn(2, 2), torch.tensor([0, 1]))], nn.CrossEntropyLoss())
    assert metrics["samples"] == 2
    assert all(torch.equal(old, new) for old, new in zip(before, model.parameters()))


def test_empty_loader_is_rejected():
    with pytest.raises(ValueError, match="no samples"):
        evaluate(nn.Linear(2, 2), [], nn.CrossEntropyLoss())


def test_batch_size_mismatch_is_rejected():
    batches = [(torch.randn(2, 2), torch.tensor([1]))]
    with pytest.raises(ValueError, match="batch sizes must match"):
        evaluate(nn.Linear(2, 2), batches, nn.CrossEntropyLoss())
