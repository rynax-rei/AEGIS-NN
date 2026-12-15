"""Compact I/Q modulation-classification baselines."""

from __future__ import annotations

import torch
from torch import nn


class IQModulationCNN(nn.Module):
    """A small 1-D CNN for two-channel I/Q windows.

    Input shape: [batch, 2, samples]. Output: unnormalised class logits.
    The model deliberately avoids assumptions about a fixed window length.
    """

    def __init__(self, num_classes: int, dropout: float = 0.2) -> None:
        super().__init__()
        if num_classes < 2:
            raise ValueError("num_classes must be at least 2")
        if not 0.0 <= dropout < 1.0:
            raise ValueError("dropout must be in [0, 1)")

        self.features = nn.Sequential(
            nn.Conv1d(2, 64, kernel_size=7, padding=3, bias=False),
            nn.BatchNorm1d(64),
            nn.GELU(),
            nn.MaxPool1d(kernel_size=2),
            nn.Conv1d(64, 128, kernel_size=5, padding=2, bias=False),
            nn.BatchNorm1d(128),
            nn.GELU(),
            nn.MaxPool1d(kernel_size=2),
            nn.Conv1d(128, 128, kernel_size=3, padding=1, bias=False),
            nn.BatchNorm1d(128),
            nn.GELU(),
            nn.AdaptiveAvgPool1d(1),
        )
        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Dropout(dropout),
            nn.Linear(128, num_classes),
        )

    def forward(self, iq: torch.Tensor) -> torch.Tensor:
        if iq.ndim != 3 or iq.shape[1] != 2:
            raise ValueError("expected I/Q input with shape [batch, 2, samples]")
        if iq.shape[-1] < 4:
            raise ValueError("each I/Q window must contain at least 4 samples")
        return self.classifier(self.features(iq))
