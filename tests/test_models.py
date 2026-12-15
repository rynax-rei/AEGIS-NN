import pytest
import torch

from aegis_nn.models import IQModulationCNN


def test_cnn_returns_logits_for_iq_batch():
    model = IQModulationCNN(num_classes=11)
    logits = model(torch.randn(4, 2, 128))
    assert logits.shape == (4, 11)


@pytest.mark.parametrize("shape", [(4, 128), (4, 1, 128), (4, 3, 128)])
def test_cnn_rejects_invalid_iq_shapes(shape):
    model = IQModulationCNN(num_classes=4)
    with pytest.raises(ValueError, match="I/Q input"):
        model(torch.randn(*shape))


def test_cnn_rejects_too_short_windows():
    model = IQModulationCNN(num_classes=4)
    with pytest.raises(ValueError, match="at least 4 samples"):
        model(torch.randn(2, 2, 3))
