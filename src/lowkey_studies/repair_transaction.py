"""Apply a planned image and its complete metadata repair together."""

from lowkey_studies.normalization_apply import NormalizationChange
from lowkey_studies.resource_acquisition import (
    AcquisitionError,
    AcquisitionPlan,
    AcquisitionResult,
    apply_acquisition,
)
from lowkey_studies.resource_transaction import (
    ResourceTransactionError,
    _check_document,  # pyright: ignore[reportPrivateUsage]
    _recover,  # pyright: ignore[reportPrivateUsage]
    _replace_document,  # pyright: ignore[reportPrivateUsage]
)


def apply_image_repair(
    change: NormalizationChange, plan: AcquisitionPlan
) -> AcquisitionResult:
    """Commit one entry, recovering newly copied files on failure."""
    document = plan.entry / "index.qmd"
    if change.path.absolute() != document:
        raise ValueError("Image plan does not match repair document")
    _check_document(document, change.before)
    result = AcquisitionResult((), ())
    try:
        result = apply_acquisition(plan)
        _check_document(document, change.before)
        _replace_document(document, change.before, change.after)
    except (OSError, ValueError) as exc:
        created = exc.created if isinstance(exc, AcquisitionError) else result.created
        raise ResourceTransactionError(str(exc), _recover(plan, created)) from exc
    return result
