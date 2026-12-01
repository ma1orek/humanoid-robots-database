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
---

# MERA Open Robot Database

Manufacturer-sourced records covering humanoids, quadrupeds, robot arms and cobots, dexterous hands, autonomous mobile robots, industrial exoskeletons and hospitality service robots. The publisher is MERA Robotics in Warsaw, Poland.

The default configuration contains humanoid robots. The `all_robots` configuration uses `data/robots.csv` for every category. Separate columns distinguish total service-robot payload from the load per tray and body width from minimum passage. Exoskeleton records describe the supported movement, power source and mass by size where published.

Each row is one model: manufacturer, country, height, mass, payload, degrees of freedom, speed, runtime, launch year, status, the source of the specification, the date the entry was last reviewed and the address of the model page on merarobotics.com in each of up to 54 languages (`url_<language code>` columns).

## Dataset details

- **Curated by:** MERA Robotics
- **Language of labels:** English (model pages exist in up to 54 languages)
- **License:** CC BY 4.0. Credit "MERA Robotics, merarobotics.com" and link to https://merarobotics.com/blog/humanoids
- **Source of truth:** https://merarobotics.com/data/humanoids.json (JSON) and https://merarobotics.com/data/humanoids.csv (CSV); GitHub copy: https://github.com/ma1orek/humanoid-robots-database
- **Free API:** https://merarobotics.com/api/humanoids (no key, CORS open), described in OpenAPI 3.1 at https://merarobotics.com/.well-known/openapi.json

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

ds = load_dataset("csv", data_files="https://merarobotics.com/data/humanoids.csv")["train"]
print(ds[0]["name"], ds[0]["height_cm"])
```

## Citation

MERA Robotics, merarobotics.com. MERA Open Robot Database. CC BY 4.0. Select the published Git revision used in your work from the [dataset history](https://merarobotics.com/en/data/#history).
