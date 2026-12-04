# MERA Open Robot Database

Compare humanoid robots, quadrupeds, robot arms and cobots, dexterous hands, autonomous mobile robots, industrial exoskeletons, service robots, professional cleaning robots, robot grippers and educational robots from manufacturers worldwide. Download the [combined JSON](data/robots.json) or [CSV](data/robots.csv), or use the public API without a key. The humanoid-only files are also available at their original paths.

| What are you comparing? | Catalogue | CSV on GitHub | API example |
| --- | --- | --- | --- |
| Humanoid height, mass and degrees of freedom | [Humanoids](https://merarobotics.com/blog/humanoids) | [Humanoids CSV](data/humanoids.csv) | [Humanoid models](https://merarobotics.com/api/robots?category=humanoid) |
| Quadruped payload and battery runtime | [Quadrupeds](https://merarobotics.com/blog/quadrupeds) | [Quadrupeds CSV](data/quadruped-robots.csv) | [Payload, runtime and sources](https://merarobotics.com/api/robots?category=quadruped&fields=name,payload_kg,runtime_h,source,verified) |
| Cobot reach, payload and repeatability | [Arms and cobots](https://merarobotics.com/blog/robot-arms) | [Arms and cobots CSV](data/robot-arms-and-cobots.csv) | [Arm specifications and cobot flag](https://merarobotics.com/api/robots?category=arm&fields=name,cobot,reach_mm,payload_kg,repeatability_mm,source,verified) |
| Hand degrees of freedom, actuator count and drive mechanism | [Robot hands](https://merarobotics.com/blog/robot-hands) | [Dexterous hands CSV](data/robot-hands.csv) | [Hand mechanisms and sources](https://merarobotics.com/api/robots?category=hand&fields=name,dof,actuators,drive,source,verified) |
| Mobile base payload, speed and footprint | [Autonomous mobile robots](https://merarobotics.com/blog/mobile-robots) | [AMR CSV](data/autonomous-mobile-robots.csv) | [Platform specifications](https://merarobotics.com/api/robots?category=mobile&fields=name,payload_kg,speed_ms,dimensions_source,source) |
| Movement assisted, power source and mass by size | [Industrial exoskeletons](https://merarobotics.com/blog/exoskeletons) | [Exoskeleton CSV](data/industrial-exoskeletons.csv) | [Manufacturer data](https://merarobotics.com/api/robots?category=exoskeleton&fields=name,supported_motion,power_type,weight_kg,weight_by_size_kg,source) |
| Tray load, total payload and minimum passage width | [Service robots](https://merarobotics.com/blog/service-robots) | [Service robots CSV](data/service-robots.csv) | [Service robot specifications](https://merarobotics.com/api/robots?category=service&fields=name,payload_kg,tray_payload_kg,min_passage_cm,source) |
| Cleaning path width, tank capacity and theoretical area per hour | [Professional cleaning robots](https://merarobotics.com/blog/cleaning-robots) | [Cleaning robots CSV](data/professional-cleaning-robots.csv) | [Cleaning specifications and sources](https://merarobotics.com/api/robots?category=cleaning&fields=name,clean_width_cm,clean_tank_l,waste_tank_l,area_per_hour_m2,source,verified) |
| Total jaw stroke, grip force and control interface | [Robot grippers](https://merarobotics.com/blog/robot-grippers) | [Grippers CSV](data/robot-grippers.csv) | [Compare gripper specifications](https://merarobotics.com/api/robots?category=gripper&fields=id,stroke_mm,grip_force_n,supply_voltage_v,interface,compatible_arms,source,verified) |
| Teaching level, programming environment and sensors | [Educational robots](https://merarobotics.com/blog/educational-robots) | [Educational robots CSV](data/educational-robots.csv) | [Compare teaching platforms](https://merarobotics.com/api/robots?category=education&fields=id,age_group,programming,sensors,connectivity,source,verified) |

Each released comparison refers to a specific Git revision. Read the [change history](https://merarobotics.com/en/data/#history) or subscribe to the [Atom feed](https://merarobotics.com/data/history/atom.xml). The dates in the feed refer to database edits.

For the latest publisher CSV in the combined table layout, download the [humanoids](https://merarobotics.com/data/categories/humanoid/robots.csv), [quadrupeds](https://merarobotics.com/data/categories/quadruped/robots.csv), [arms and cobots](https://merarobotics.com/data/categories/arm/robots.csv), [hands](https://merarobotics.com/data/categories/hand/robots.csv), [autonomous mobile robots](https://merarobotics.com/data/categories/mobile/robots.csv), [industrial exoskeletons](https://merarobotics.com/data/categories/exoskeleton/robots.csv), [service robots](https://merarobotics.com/data/categories/service/robots.csv), [professional cleaning robots](https://merarobotics.com/data/categories/cleaning/robots.csv), [robot grippers](https://merarobotics.com/data/categories/gripper/robots.csv) or [educational robots](https://merarobotics.com/data/categories/education/robots.csv) export.

Use the source link and review date on each record to check the original measurement. A missing value is null in JSON and an empty cell in CSV. The country field identifies the manufacturer. For distribution or rental availability, consult the provider separately.

Maintained by [MERA Robotics](https://merarobotics.com), a technology company from Warsaw, Poland. Licence: [CC BY 4.0](LICENSE). Please credit **"MERA Robotics, merarobotics.com"** and link to the [data and methodology page](https://merarobotics.com/en/data/).

This describes the market. It is not a MERA offer or stock. The dataset contains **no prices** and **no manufacturer photos**. Specifications come from manufacturer pages and may change: confirm them with the manufacturer before you buy.

## Files

| File | What it is |
| --- | --- |
| [`data/humanoids.json`](data/humanoids.json) | The humanoid series: a `meta` block (licence, attribution, field descriptions) and a `models` array |
| [`data/humanoids.csv`](data/humanoids.csv) | The same models as one table (UTF-8, RFC 4180, empty cell = no value), with one `url_<language code>` column per language |
| [`data/robots.json`](data/robots.json) | All supported categories with model-specific fields, sources and language links |
| [`data/robots.csv`](data/robots.csv) | The same as one table, with a `category` column and uses separated by semicolons |
| [`CITATION.cff`](CITATION.cff) | Citation metadata (GitHub shows a "Cite this repository" button) |
| [`huggingface/README.md`](huggingface/README.md) | Dataset card for Hugging Face |
| [`kaggle/dataset-metadata.json`](kaggle/dataset-metadata.json) | Metadata for Kaggle |

A [daily GitHub Action](.github/workflows/update-data.yml) downloads the production JSON and CSV and checks the model IDs. The category CSV files exported from the combined dataset contain the corresponding rows from `robots.csv`, preserving all columns and sources. The combined GitHub download omits the catalogue’s manufacturer-photo URL column. Use the model page in each row to view the manufacturer’s image credits. To regenerate them in a checkout, run `python3 scripts/export_category_csv.py`. The live versions are:

- JSON: <https://merarobotics.com/data/humanoids.json>
- CSV: <https://merarobotics.com/data/humanoids.csv>
- All categories, JSON: <https://merarobotics.com/data/robots.json>
- All categories, CSV: <https://merarobotics.com/data/robots.csv>
- Quadruped robot catalogue: <https://merarobotics.com/blog/quadrupeds>
- Data page in 54 languages: <https://merarobotics.com/en/data/>

## Fields

| Field | Meaning |
| --- | --- |
| `id` | Stable slug, also the last segment of the model page address |
| `name`, `manufacturer`, `model` | Display name, manufacturer, model name |
| `country`, `country_name` | ISO 3166-1 alpha-2 code and English name of the manufacturer country; `null` when not established |
| `status` | `shipping`, `preorder`, `research`, `in-development`, `unconfirmed` or `obsolete`; `status_label` is the English label |
| `release_year` | Year of the first public presentation or launch |
| `height_cm`, `weight_kg`, `payload_kg` | Height, mass and payload as stated by the manufacturer |
| `drive`, `actuators`, `fingers` | Hand drive mechanism, number of active joints, and finger count |
| `cobot`, `reach_mm`, `repeatability_mm` | Collaborative-arm flag, maximum reach and pose repeatability in millimetres |
| `stroke_mm`, `grip_force_n`, `supply_voltage_v` | Gripper total stroke in millimetres, maximum grip force in newtons and supply voltage in volts where specified |
| `interface`, `compatible_arms` | Gripper control interface and robot arm brands the manufacturer names as compatible |
| `age_group`, `programming`, `sensors`, `connectivity` | Manufacturer’s intended teaching level or age group, programming environments, sensors and connection options |
| `dof` | Degrees of freedom as stated by the manufacturer (configurations differ) |
| `speed_ms`, `runtime_h` | Speed in metres per second and battery runtime in hours |
| `manufacturer_url` | Manufacturer page of the model |
| `source` | Page the specifications were taken from |
| `verified` | Date (YYYY-MM-DD) of the last review of the entry by MERA Robotics |
| `pages` | Language code to the address of the model page on merarobotics.com, only for languages where the page exists (Polish and English for every model) |

Where the sources give no value, the field is `null` in JSON and empty in CSV. Nothing is guessed.

## Free API

No key, no registration, CORS open to all origins, `Cache-Control` and `ETag` set.

```bash
# list with filters (manufacturer, country, status, q, release_year, sort, fields, limit, offset, lang)
curl "https://merarobotics.com/api/humanoids?manufacturer=Unitree&lang=de"

# one model with its page addresses in every language
curl "https://merarobotics.com/api/humanoids/unitree-g1"

# all categories (category: humanoid, quadruped, arm, hand, mobile, exoskeleton, service, cleaning, gripper or education)
curl "https://merarobotics.com/api/robots?category=quadruped&use=inspection"
curl "https://merarobotics.com/api/robots/boston-dynamics-spot"
```

The API is described in [OpenAPI 3.1](https://merarobotics.com/.well-known/openapi.json). The same data is available to AI assistants through the MERA Robotics MCP server (`https://merarobotics.com/mcp`, tools `search_humanoid_database` and `get_humanoid_model`, and for all categories `search_robot_database` and `get_robot_model`).

## Use the data

Try the [arm comparison notebook](examples/compare-robot-arms.ipynb) in Jupyter or [open it in Google Colab](https://colab.research.google.com/github/ma1orek/humanoid-robots-database/blob/main/examples/compare-robot-arms.ipynb). Set the part mass, tool mass and required reach. The example returns the matching model IDs, flags missing measurements and exports a CSV with the specification source, review date and dataset revision for each match.

```python
import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/ma1orek/humanoid-robots-database/main/data/humanoids.csv")
print(df[df.status == "shipping"][["name", "manufacturer", "height_cm", "weight_kg", "dof"]].head())
```

### Check a model before comparing it

Searching for “G1” also returns the G1-D and G1 Plus. This JavaScript example lists their IDs alongside the catalogue page, the original specification and MERA’s review date.

```js
const url = new URL("https://merarobotics.com/api/humanoids");
url.search = new URLSearchParams({
  manufacturer: "Unitree", q: "G1", lang: "en", fields: "id,height_cm,url,source,verified"
});
const response = await fetch(url);
if (!response.ok) throw new Error(`Catalogue request failed (${response.status})`);
const { models } = await response.json();
for (const model of models) {
  console.log(model.id, model.height_cm, model.url, model.source, model.verified);
}
```

For `unitree-g1`, open the catalogue page in `url` to ask about that model or [compare the G1 and H2 side by side](https://merarobotics.com/blog/humanoids/compare/unitree-g1--unitree-h2). Follow `source` to check which configuration the manufacturer measured.

### Why is a measurement missing?

Check which configuration the ID represents before using a measurement in a comparison. For example, [HMND 01 Alpha](https://merarobotics.com/blog/humanoids/humanoid-ai-hmnd-01) has one family ID, `humanoid-ai-hmnd-01`. Humanoid lists a mass of 300 kg for the [wheeled version](https://thehumanoid.ai/hmnd-01-alpha-wheeled/) and 90 kg for the [bipedal version](https://thehumanoid.ai/hmnd-01-alpha-bipedal/). The family record has an empty `weight_kg` in CSV and `null` in JSON. When screening by transport weight, keep that record for manual review and specify the variant when asking for dimensions or a quote.

## Which payload figure applies to my task?

Start with the model ID and the configuration in `source`. A single `payload_kg` cannot express every load limit. A blank CSV cell or a JSON `null` leaves that part of the comparison open.

- **Restaurant delivery.** For `pudu-bellabot-pro`, the 40 kg total limit and 10 kg limit per tray apply together. A 32 kg load with 11 kg on one tray exceeds the tray limit. Check both `payload_kg` and `tray_payload_kg`, then measure the narrowest clear passage. [Reproduce the 80 cm, 32 kg, 11 kg example](https://merarobotics.com/en/tools/restaurant-delivery-robot/#fit=80,32,11) · [PUDU specifications](https://www.pudurobotics.com/en/products/bellabotpro)
- **Robot grippers.** For `onrobot-rg2`, OnRobot gives a 2 kg limit for a force-fit grip and 5 kg for a form-fit grip. The single payload field is empty. Check the part geometry, fingertips and grip method before choosing either figure. [Compare RG2 and RG6](https://merarobotics.com/blog/robot-grippers/compare/onrobot-rg2--onrobot-rg6) · [OnRobot datasheet](https://onrobot.com/storage/datasheets/rg2/datasheet_rg2_v1.8_en.pdf)
- **Robot arms.** A 1.2 kg part and 0.8 kg of tooling put 2 kg on the wrist. Use that total and the required reach for a shortlist. Check the manufacturer's load diagram, the centre of gravity and the intended motion for the actual installation. [Arm selector](https://merarobotics.com/en/tools/robot-arm-selector/)

For a teaching lab, students can compare these published limits with a scored manipulation task. [SO-101 and G1 EDU lab planning guide](https://merarobotics.com/blog/which-humanoid-robot-for-university-research-lab-where-to-buy-europe)

## Suggest a correction

[Open the data correction form](https://github.com/ma1orek/humanoid-robots-database/issues/new?template=data-correction.yml). Give the model ID, the proposed value and unit, and a link to the manufacturer specification or original research. The form on each MERA model page also carries its record link. A submitted correction is reviewed before an entry is changed.

## How to cite

> MERA Robotics (2026). MERA Open Robot Database. https://merarobotics.com/en/data/ (CC BY 4.0)

To cite the exact data behind a result, open the JSON or CSV you used on GitHub and [press **Y** to show the permanent URL](https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files), then copy it from the address bar. Include the model IDs for a comparison. For example, the [humanoid JSON at revision `6d28efe`](https://github.com/ma1orek/humanoid-robots-database/blob/6d28efe32f1cdcc504fcaf49869b9b6da9af38e1/data/humanoids.json) records `height_cm` as 132 for `unitree-g1` and 182 for `unitree-h2`.

The BibTeX entry below cites the combined JSON snapshot committed on **4 December 2026**, with **801 models in 10 categories**. [Download those exact JSON bytes](https://raw.githubusercontent.com/ma1orek/humanoid-robots-database/f6c96967201a5163db9c39af65ef4066354c17ee/data/robots.json). The SHA-256 digest is `352473a552bc0a538847d0f9c17b98f0fa78ddcc9125e254aaa2e399480845e6`. For another snapshot, use its commit, year and file permalink.

```bibtex
@misc{mera_open_robot_database_f6c9696,
  author       = {{MERA Robotics}},
  title        = {MERA Open Robot Database},
  year         = {2026},
  version      = {f6c96967201a5163db9c39af65ef4066354c17ee},
  url          = {https://github.com/ma1orek/humanoid-robots-database/blob/f6c96967201a5163db9c39af65ef4066354c17ee/data/robots.json},
  note         = {CC BY 4.0. Source: MERA Robotics, merarobotics.com}
}
```

## Found a mistake?

Write to contact@merarobotics.com with the model id and the correct value with its source. Corrections are made in the MERA Robotics catalogue and reach this repository with the next daily update.
