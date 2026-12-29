"""Report all estimates, the common subset and the specified head-to-head comparison."""
import csv
import json

from seoul_benchmark import errors
from width_calibration import OUT, records, predict


def predictions(rows, models):
    return [dict(index=r["index"], archive=r["archive"], field=r["field"],
                 **{key: predict(r, model) for key, model in models.items()})
            for r in rows if r["archive"] in (2, 3)]


def score(rows, names):
    def residual(r, name):
        return r[name]-r["field"]

    shared = [r for r in rows if all(r[n] is not None for n in names)]
    paired = [r for r in rows if r["raw"] is not None and r["plane_scaled"] is not None]
    diff = [abs(residual(r, "plane_scaled"))-abs(residual(r, "raw")) for r in paired]
    result = dict(total=len(rows), common_n=len(shared), paired_n=len(paired),
                  improved=sum(x < 0 for x in diff), worse=sum(x > 0 for x in diff),
                  equal=sum(x == 0 for x in diff))
    for key, subset in [("available", rows), ("common", shared), ("paired", paired)]:
        result[key] = {n: errors([residual(r, n) for r in subset if r[n] is not None])
                       for n in names}
    return result


def evaluate():
    models = json.loads((OUT/"models.json").read_text())
    rows = predictions(records(), models)
    if len(rows) != 344:
        raise ValueError("Expected both evaluation archives")
    with (OUT/"predictions.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, rows[0])
        writer.writeheader()
        writer.writerows(rows)
    report = {"combined": score(rows, models)}
    for a in (2, 3):
        report[str(a)] = score([r for r in rows if r["archive"] == a], models)
    (OUT/"comparison.json").write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
    return report


if __name__ == "__main__":
    for label, group in evaluate().items():
        print(label, group["common_n"], group["paired_n"], group["improved"], group["worse"])
        for key, values in group["available"].items():
            print(key, values["n"], round(values["mae_m"], 4),
                  round(group["common"][key]["mae_m"], 4), round(group["paired"][key]["mae_m"], 4))
