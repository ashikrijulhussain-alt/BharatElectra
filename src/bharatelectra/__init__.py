"""BharatElectra: reproducible research utilities for electoral data."""
from .demographics import describe_religion_context, validate_demographic_context
from .metrics import derive_electoral_metrics
from .statistics import bootstrap_mean_interval, fit_association_ols, pearson_correlation
from .validation import validate_panel, validate_source_register

__version__ = "0.1.0"
__all__ = [
    "bootstrap_mean_interval",
    "derive_electoral_metrics",
    "describe_religion_context",
    "fit_association_ols",
    "pearson_correlation",
    "validate_demographic_context",
    "validate_panel",
    "validate_source_register",
]
