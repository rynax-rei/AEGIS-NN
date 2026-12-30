"""Reusable training and evaluation loops for I/Q modulation classifiers.

Data loaders must yield (I/Q windows, integer class labels). Metrics are sample-weighted,
so a short final batch does not skew the epoch averages.
"""
from __future__ import annotations

from typing import Iterable

import torch
from torch import nn


def _run_epoch(
    model: nn.Module,
    batches: Iterable[tuple[torch.Tensor, torch.Tensor]],
    criterion: nn.Module,
    device: torch.device,
    optimizer: torch.optim.Optimizer | None,
) -> dict[str, float]:
    training = optimizer is not None
    model.train(training)
    total_loss = 0.0
    correct = 0
    samples = 0

    context = torch.enable_grad() if training else torch.no_grad()
    with context:
        for iq, labels in batches:
            iq = iq.to(device=device, dtype=torch.float32)
            labels = labels.to(device=device, dtype=torch.long).reshape(-1)
            if iq.shape[0] != labels.shape[0]:
                raise ValueError("I/Q batch and label batch sizes must match")
            if training:
                optimizer.zero_grad(set_to_none=True)
            logits = model(iq)
            if logits.ndim != 2 or logits.shape[0] != labels.shape[0]:
                raise ValueError("model must return [batch, classes] logits")
            loss = criterion(logits, labels)
            if training:
                loss.backward()
                optimizer.step()

            count = labels.numel()
            total_loss += float(loss.detach()) * count
            correct += int((logits.detach().argmax(dim=1) == labels).sum())
            samples += count

    if samples == 0:
        raise ValueError("data loader yielded no samples")
    return {"loss": total_loss / samples, "accuracy": correct / samples, "samples": float(samples)}


def train_epoch(
    model: nn.Module,
    batches: Iterable[tuple[torch.Tensor, torch.Tensor]],
    optimizer: torch.optim.Optimizer,
    criterion: nn.Module,
    device: torch.device | str = "cpu",
) -> dict[str, float]:
    """Train for one epoch and return sample-weighted loss/accuracy."""
    return _run_epoch(model, batches, criterion, torch.device(device), optimizer)


def evaluate(
    model: nn.Module,
    batches: Iterable[tuple[torch.Tensor, torch.Tensor]],
    criterion: nn.Module,
    device: torch.device | str = "cpu",
) -> dict[str, float]:
    """Evaluate without gradients or optimizer updates."""
    return _run_epoch(model, batches, criterion, torch.device(device), None)
