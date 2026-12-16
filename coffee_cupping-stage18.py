# === Stage 18: Массовое обновление ===
# Project: CoffeeCupping
def bulk_update_cupping_sessions(cupping_sessions, parties, batch_id=None, roasts=None, score=None, notes=None):
    """
    Массовое обновление выбранных партий с предварительным просмотром.

    Находит партии по одному или нескольким условиям:
    - batch_id: обновить только партию с этим id
    - roasts: список id обжарок, партии которых в выборке
    - score: обновить оценку всех партий
    - notes: обновить заметки всех партий

    Возвращает список объектов BulkUpdateResult с предварительным состоянием.
    """
    results = []

    for batch in parties:
        if batch_id is not None and batch.id != batch_id:
            continue
        if roasts is not None and batch.roast_id not in roasts:
            continue

        changes = {}
        if score is not None:
            changes["score"] = score
        if notes is not None:
            changes["notes"] = notes

        if not changes:
            continue

        preview = BulkUpdatePreview(
            batch_id=batch.id,
            batch_name=batch.name,
            country=batch.country,
            roast_id=batch.roast_id,
            changes=changes,
        )
        results.append(preview)

    return results


class BulkUpdatePreview:
    def __init__(self, batch_id, batch_name, country, roast_id, changes):
        self.batch_id = batch_id
        self.batch_name = batch_name
        self.country = country
        self.roast_id = roast_id
        self.changes = changes

    def __repr__(self):
        change_str = ", ".join(f"{k}={v!r}" for k, v in self.changes.items())
        return (
            f"BulkUpdatePreview(batch_id={self.batch_id!r}, "
            f"batch_name={self.batch_name!r}, country={self.country!r}, "
            f"roast_id={self.roast_id!r}, changes=({change_str}))"
        )


def preview_changes(cupping_sessions, parties, batch_id=None, roasts=None, score=None, notes=None):
    previews = bulk_update_cupping_sessions(
        cupping_sessions, parties, batch_id=batch_id, roasts=roasts, score=score, notes=notes
    )
    affected = len(previews)
    total_batches = len(previews)
    return affected, total_batches, previews
