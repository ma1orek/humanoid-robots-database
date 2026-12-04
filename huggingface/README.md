---
license: cc-by-4.0
pretty_name: MERA Open Robot Database
language:
  - en
tags:
  - robotics
  - humanoid-robots
  - robot-specifications
  - tabular
  - open-data
size_categories:
  - n<1K
configs:
  - config_name: default
    default: true
    data_files:
      - split: train
        path: data/humanoids.csv
  - config_name: all_robots
    data_files:
      - split: train
        path: data/robots.csv
  - config_name: professional_cleaning_robots
    data_files:
      - split: train
        path: data/professional-cleaning-robots.csv
  - config_name: robot_grippers
    data_files:
      - split: train
        path: data/robot-grippers.csv
  - config_name: educational_robots
    data_files:
      - split: train
        path: data/educational-robots.csv
---

# MERA Open Robot Database

Manufacturer-sourced records covering humanoids, quadrupeds, robot arms and cobots, dexterous hands, autonomous mobile robots, industrial exoskeletons, hospitality service robots, professional cleaning robots, robot grippers and educational robots. The publisher is MERA Robotics in Warsaw, Poland.

The default configuration contains humanoid robots. The `all_robots` configuration uses `data/robots.csv` for every category. Separate columns distinguish total service-robot payload from the load per tray and body width from minimum passage. Exoskeleton records describe the supported movement, power source and mass by size where published. The `professional_cleaning_robots` configuration selects the cleaning models from the combined table. Cleaning path width is in centimetres, tank capacities are in litres and `area_per_hour_m2` is the manufacturer’s theoretical cleaning rate in m² per hour.

Each row is one model: manufacturer, country, height, mass, payload, degrees of freedom, speed, runtime, launch year, status, the source of the specification, the date the entry was last reviewed and the address of the model page on merarobotics.com in each of up to 54 languages (`url_<language code>` columns).

## Dataset details

- **Curated by:** MERA Robotics
- **Language of labels:** English (model pages exist in up to 54 languages)
- **License:** CC BY 4.0. Credit "MERA Robotics, merarobotics.com" and link to the [data and methodology page](https://merarobotics.com/en/data/).
- **Download:** [CSV for all categories](https://github.com/ma1orek/humanoid-robots-database/blob/main/data/robots.csv), [combined JSON](https://github.com/ma1orek/humanoid-robots-database/blob/main/data/robots.json) or [humanoid-only CSV](https://github.com/ma1orek/humanoid-robots-database/blob/main/data/humanoids.csv).
- **Free API:** [All robots](https://merarobotics.com/api/robots) and [humanoids](https://merarobotics.com/api/humanoids). Both accept requests without a key. See the [OpenAPI description](https://merarobotics.com/.well-known/openapi.json).

## Columns

`id`, `name`, `manufacturer`, `model`, `country` (ISO 3166-1 alpha-2), `country_name`, `status` (`shipping`, `preorder`, `research`, `in-development`, `unconfirmed`, `obsolete`), `status_label`, `release_year`, `height_cm`, `weight_kg`, `payload_kg`, `dof` (degrees of freedom), `speed_ms`, `runtime_h`, `manufacturer_url`, `source`, `verified` (date of the last review), and one `url_<language code>` column per language (empty where the model page does not exist in that language).

## Quality and limits

- An empty cell means the sources give no value. Nothing is guessed.
- The dataset describes the market, not MERA stock. It has no prices and no manufacturer photos.
- Specifications come from manufacturer pages and may change. Confirm them with the manufacturer before you buy.
- Degrees of freedom, payload and runtime depend on the configuration of the robot and are given as the manufacturer states them.

## Load it

```python
from datasets import load_dataset

revision = "00742e65a788dde6ef4fb62e0b2826db6ef2769c"
files = f"https://raw.githubusercontent.com/ma1orek/humanoid-robots-database/{revision}/data"
ds = load_dataset("csv", data_files=f"{files}/robot-arms-and-cobots.csv")["train"]
print(ds[0]["name"], ds[0]["payload_kg"], ds[0]["reach_mm"])
```

To compare arms for a specific task and export a shortlist with sources, [run the notebook in Colab](https://colab.research.google.com/github/ma1orek/humanoid-robots-database/blob/main/examples/compare-robot-arms.ipynb) or [view its code on GitHub](https://github.com/ma1orek/humanoid-robots-database/blob/main/examples/compare-robot-arms.ipynb).

## Citation

MERA Robotics, merarobotics.com. MERA Open Robot Database. CC BY 4.0. Select the published Git revision used in your work from the [dataset history](https://merarobotics.com/en/data/#history).
