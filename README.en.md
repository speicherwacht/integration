<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/speicherwacht/integration/main/assets/github/readme-header-dark@2x.png">
  <img alt="Speicherwacht – Every charge. Every cycle." src="https://raw.githubusercontent.com/speicherwacht/integration/main/assets/github/readme-header-light@2x.png" width="640">
</picture>

[![HACS Default](https://img.shields.io/badge/HACS-Default-005B8C.svg)](https://hacs.xyz/)
[![Release](https://img.shields.io/github/v/release/speicherwacht/integration?color=007D7F)](https://github.com/speicherwacht/integration/releases)
[![CI](https://github.com/speicherwacht/integration/actions/workflows/ci.yml/badge.svg)](https://github.com/speicherwacht/integration/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-F5A623.svg)](LICENSE)
[![Demo](https://img.shields.io/badge/Demo-sample_data-F5A623.svg)](https://speicherwacht.github.io/integration/?lang=en)

[Deutsch](https://github.com/speicherwacht/integration/blob/main/README.md) · **English**

**How well does my battery storage really work?** Speicherwacht is a Home Assistant integration that turns the existing counters of your home or balcony battery into its efficiency per month and year, full cycles, rest loss and the capacity you can actually take out – vendor-neutral, read-only, no cloud.

**Try it without installing:** the [demo](https://speicherwacht.github.io/integration/?lang=en) shows the card, device page, health check and report for four batteries – healthy, ageing, balcony storage, freshly set up – with made-up values, but computed by the integration's own code.

> **Templates:** The Fronius template is tested on a real installation, the others were built from the source code of the respective integration.

## Contents

- [What Speicherwacht does](#what-speicherwacht-does) · [Requirements](#requirements) · [Installation](#installation) · [Setup](#setup)
- [Entities](#entities) · [Card](#card) · [Action "Report"](#action-report) · [Health check](#health-check) · [Notifications](#notifications) · [How it calculates](#how-it-calculates) · [Limits](#limits)
- [Troubleshooting](#troubleshooting) · [Privacy](#privacy) · [Removal](#removal) · [Related projects](#related-projects)

## What Speicherwacht does

- **Efficiency** per month, year and total (per day, disabled by default): discharge against charge, corrected by the change of the state of charge. Without this correction a monthly value swings with the level at the end of the month.
- **Rest days apart:** days on which the battery hardly works (winter, emergency reserve, maintenance) do not count into the efficiency; their losses are shown as a separate attribute.
- **Full cycles** since commissioning and in the current year, optionally **warranted throughput used** in %.
- **Rest loss:** mean power the resting battery loses (mostly the battery management's own consumption).
- **Capacity (estimated):** energy taken out in discharges from full to empty, compared with the data sheet.
- **Look-back from day one:** Speicherwacht works from Home Assistant's long-term statistics, so the time before the setup counts too.
- **Own dashboard card** with findings, figures and the last twelve months, no extra cards from the Marketplace.
- **Report for any period** by action, per month.
- **Notification** by blueprint when a check of the health check turns conspicuous – in the bell and, optionally, on the phone.
- **Repair issues** when a source is missing, unavailable for long or has a wrong unit.
- No storage file of its own, no extra write load on SD cards.

<img src="https://raw.githubusercontent.com/speicherwacht/integration/main/assets/screenshots/geraet.png" alt="Device of a battery storage with efficiency per month, year and overall, rest loss, estimated capacity, full cycles and the three checks of the health check (German UI)" width="720">

## Requirements

- Home Assistant **2026.4** or newer, with the recorder.
- Three entities of your battery, each **with long-term statistics**:
  - **energy charged** and **energy discharged** as lifetime counters (Wh, kWh or MWh; state class `total` or `total_increasing`),
  - **state of charge** in % (state class `measurement`).
- The **usable capacity** from the data sheet.
- **Only power (W), no counters?** Create one counter for charging and one for discharging with the *Integral* helper (Settings → Devices & services → Helpers → Integral, method "Left"). The look-back then starts when the helpers were created.

## Installation

From Home Assistant 2026.11 Speicherwacht is in the built-in Marketplace, in older versions in the [HACS](https://hacs.xyz/) default list.

1. *Settings → Marketplace → Browse*, search for **Speicherwacht** → *Install* (before 2026.11: in HACS → *Download*).
2. Restart Home Assistant.
3. *Settings → Devices & services → Add integration → Speicherwacht*.

**One click:** [![Open in the Marketplace](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=speicherwacht&repository=integration&category=integration) → install, restart Home Assistant → [![Add integration](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=speicherwacht)

## Setup

The first step lists the storages Speicherwacht detected plus "Map entities myself". In the second step you check the entities and enter the usable capacity. What the counters measure and the warranted throughput are below in the collapsed section "More"; the default mostly fits.

| Source | Integration | Status |
| --- | --- | --- |
| Fronius GEN24 with battery | core `fronius` with Modbus TCP (HA 2026.9+) | tested |
| Huawei SUN2000 with LUNA2000 | [huawei_solar](https://github.com/wlcrs/huawei_solar) | experimental (beta) |
| Deye and others via Solarman logger | [solarman](https://github.com/davidrapan/ha-solarman) | experimental (beta) |
| Anker SOLIX Solarbank 1–4 | [anker_solix](https://github.com/thomluther/ha-anker-solix) | experimental (beta) |
| Anker SOLIX Solarbank 4, Max, XE | [anker_solix_official](https://github.com/anker-charging/ha-anker-solix-official) | experimental (beta) |
| GoodWe ET, EH, BT, BH | core `goodwe` | experimental (beta) |
| Victron with BMV, SmartShunt or Lynx | core `victron_gx` | experimental (beta) |
| SolarEdge StorEdge | [solaredge_modbus_multi](https://github.com/WillCodeForCats/solaredge-modbus-multi) | experimental (beta) |
| SolarEdge StorEdge | Core `solaredge_modbus` (HA 2026.10 and later) | experimental (beta) |
| SolaX, Sofar | [solax_modbus](https://github.com/wills106/homeassistant-solax-modbus) | experimental (beta) |
| Sungrow SH | [Modbus YAML by mkaiser](https://github.com/mkaiser/Sungrow-SHx-Inverter-Modbus-Home-Assistant) | experimental (beta) |
| Sigenergy SigenStor | [sigen](https://github.com/TypQxQ/Sigenergy-Local-Modbus) | experimental (beta) |
| Zendure SolarFlow, Hyper, Hub | [zendure_ha](https://github.com/Zendure/Zendure-HA) | experimental (beta) |
| Marstek Venus E | [marstek_modbus](https://github.com/ViperRNMC/marstek_venus_modbus) or [Marstek Modbus Suite](https://github.com/sphings79/marstek-modbus-suite) | experimental (beta) |
| all others | map entities yourself | – |

**Your storage is missing or a beta template does not fit?** Feel free to let us know ([Reporting issues](#reporting-issues), with the report for a bug report): that is how a template comes about.

- **Own mapping:** if your battery is set up in the energy dashboard, Speicherwacht proposes its counters, state of charge and capacity from there. Otherwise, if you have set up [Tarifwacht](https://github.com/tarifwacht/integration) with a battery, Speicherwacht proposes the counters from there.
- **Fronius:** without Modbus TCP the integration has no battery counters; then map them yourself (e.g. with Integral helpers).
- **Anker SOLIX (cloud):** the lifetime counters come only by MQTT with the owner account, and the integration creates them only once you no longer exclude the category `solarbank_energy` in its options. The setup points this out.
- **GoodWe:** only ET, EH, BT and BH have battery counters; ES, EM and BP report the state of charge only.
- **Victron:** the counters come from the battery monitor (BMV, SmartShunt, Lynx). A battery connected by CAN-BMS only has none. The system's "DC battery charge/discharge energy" start at 0 after every restart and are not usable.
- **SolarEdge (`solaredge_modbus_multi`):** battery entities exist only with the option "Auto-Detect Batteries". With LG and BYD batteries the counters sometimes drop to 0; the integration then holds the old value and Speicherwacht reports "counters and state of charge disagree".
- **SolarEdge (core `solaredge_modbus`):** one storage per battery ("Battery 1" to "Battery 3"). "Energy imported" is charged, "Energy exported" discharged. The capacity ("Usable capacity") is disabled; once enabled, Speicherwacht suggests it. If a counter falls back, the integration holds the highest value; Speicherwacht then reports "counters and state of charge disagree". Inverters that do not expose their battery over Modbus only have "Storage state of charge" without counters. The Marketplace integration of the same name by binsentsu replaces the core integration and has other entities; map those yourself.
- **SolaX:** "Battery Input Energy Total" and "Battery Output Energy Total" are disabled; enable them and reload the integration. The setup points this out.
- **Sungrow:** according to the package, "Battery level" runs from 0 to 100 % between the inverter's minimum and maximum state of charge. The estimated capacity then shows only that window; if it is much narrower than the whole battery, enter its capacity.
- **Sigenergy:** Speicherwacht takes the plant's counters (Modbus protocol v2.7 and later). Older firmware lacks them; then map the inverter's counters yourself.
- **Zendure:** the integration sums up the counters from the battery power; the device has none. Speicherwacht can then only check that these values are consistent. After renaming the device in the Zendure app, choose the entities again under *Reconfigure*.
- **Marstek:** Venus E only. On Venus A and D the solar power passes through the discharge counter; they are not detected. The counters measure at the socket, i.e. the whole storage.
- **The counters measure:** *the battery* (DC, e.g. the inverter's battery counters) or *the whole storage* (AC, e.g. a plug meter in front of a balcony battery). Values of the two boundaries are not comparable; AC includes the inverter losses.
- **Warranted throughput (optional):** the energy in MWh your warranty covers. Adds the sensor "Warranted throughput used".
- **Reconfigure:** Devices & services → Speicherwacht → ⋮ → *Reconfigure*. On top the form sums up the entry (template or own mapping, counters and unit, state of charge, capacity from the data sheet and estimated, what is evaluated, data since) and lists under "Missing" what a gap costs, e.g. "State of charge … does not exist: for new days no efficiency, no rest loss, no estimated capacity". Saving without opening "More" keeps its values as they are.

After the setup Speicherwacht calculates after about a minute and then every hour (shortly after :12, once Home Assistant has written the hourly statistics).

### Maxxisun: sum the single batteries

The Maxxisun integration's (MaxxiChargeConnect) total values for charging and discharging the battery are calculated (PV minus CCU) and were off by 15–30 % in a checked case. The sum of the powers of the single batteries, by contrast, matched the change of the stored energy within 2–3 %. So map them like this:

1. Two template sensors (*Settings → Devices & services → Helpers → Template → Template sensor*, unit W, device class power, state class measurement): the charging powers of all batteries added up, and the same for the discharging powers, e.g. `{{ states('sensor.<battery_1_charge>') | float(0) + states('sensor.<battery_2_charge>') | float(0) }}`.
2. On each of the two an *Integral* helper (method "Left", metric prefix k, time unit hours, i.e. kWh). These are the counters for charging and discharging.
3. The state of charge as a template sensor from the stored energy (unit %, state class measurement):
   ```jinja
   {{ (states('sensor.maxxisun1_batterie_kapazitat') | float(0) / <usable capacity in Wh> * 100) | round(1) }}
   ```
   The usable capacity is the sum of the batteries; enter the same number in Speicherwacht.

Then choose "Map entities myself" in Speicherwacht and take these three entities (entity ids depend on the device name). The look-back starts when the helpers were created.

## Entities

| Entity | Meaning |
| --- | --- |
| Efficiency month / year / total | discharge plus change of the stored energy, divided by charge, over the operating days. "total" starts with the counters' long-term statistics. |
| Efficiency today | as above for the current day; disabled by default because a single day depends strongly on the state of charge at its boundaries |
| Full cycles total | discharge since commissioning (counter reading) divided by the capacity |
| Full cycles year | discharge in the calendar year divided by the capacity |
| Warranted throughput used | discharge since commissioning in % of the warranted throughput (only if entered) |
| Rest loss | mean power lost while resting over the last 30 days, in W |
| Capacity (estimated) | median energy per 100 % state of charge from discharges from full to empty (90 days) |
| Report for a bug report | button under *Diagnostic*: shows a short report to copy into an issue, see [Reporting issues](#reporting-issues) |

Attributes show what a value is made of: charged, discharged, change of stored energy, operating and rest days, loss on rest days, boundary, period. If a value is unknown, `reason` says why:

| `reason` | Meaning |
| --- | --- |
| `not_analysed_yet` | not calculated yet (about a minute after the start) |
| `no_recorder` | recorder not active |
| `no_data` | no counter values in the period |
| `too_little_charge` | less charged than one capacity (day: half) |
| `no_soc` | no state of charge at the day boundaries |
| `too_few_rest_hours` | fewer than 24 rest hours in 30 days |
| `soc_rose_at_rest` | state of charge rose while resting – charging past the counters or a drifting state of charge; the computed value is in the attribute `raw_watts` |
| `too_few_discharges` | fewer than three discharges from full to empty in 90 days |

## Card

Speicherwacht brings its own card, no extra cards from the Marketplace needed: *Edit dashboard → Add card* and search for "Speicherwacht". Speicherwacht adds the dashboard resource itself (*Settings → Dashboards → ⋮ → Resources*, removed again with the last entry; with resources in YAML mode Home Assistant loads the card directly instead).

<img src="https://raw.githubusercontent.com/speicherwacht/integration/main/assets/screenshots/card.png" alt="Card of a battery: three green findings, the year's efficiency large with month and total, tiles for estimated capacity with a bar, rest loss, full cycles and warranted throughput, below bars of the energy charged and discharged in the last twelve months with the efficiency per month" width="600">

- **Findings:** the three checks of the [health check](#health-check) with a dot (green, red, grey) and the deciding figure. If a check cannot judge yet, it says what is missing, e.g. "only 1 of 3 discharges from full to empty in 90 days" or "comparison with last year from Nov 2027 at the earliest". Open repair issues of the battery are shown in orange above; a click leads to *Repairs*.
- **Figures:** the calendar year's efficiency large, month and total beside it, below where the counters measure; estimated capacity with a bar against the data sheet (mark at 80 %), rest loss, full cycles and warranted throughput (if set). An unknown value comes with its reason.
- **Months:** energy charged and discharged in the last twelve months, the efficiency per month above, computed like the [action "Report"](#action-report). Months of the current year are strong, those before paler. Speicherwacht computes the figures from the hourly values it reads anyway: the card queries no statistics, and the counters' unit does not matter.

A click on a value opens the sensor; hovering over it with the mouse, a short sentence explains what it shows. The card finds its entities itself (independent of language and entity IDs); you only pick a battery if there are several. The heading is the battery's name.

```yaml
type: custom:speicherwacht-card
# device_id: …                 # only with several batteries
# sections: [health, figures]  # only these sections (health, figures, months)
# title: Battery               # own heading; a single space hides it
```

**The card does not show up in the search?** Home Assistant loads it with the integration, so only after the restart with an entry set up. Then reload the page once (Ctrl+F5); in the Companion app reset the frontend cache. Whether the file is there shows `http://<HA address>:8123/speicherwacht/speicherwacht-card.js`.

The sensors can of course go on a dashboard like any other, e.g. as tiles.

## Action "Report"

*Settings → Developer tools → Actions* → **Speicherwacht: Report**, choose the storage and the period, "Show response". The response can be used in scripts and automations too (`response_variable`). It holds the same figures as the sensors, only for any period, also before the setup, and per month.

```yaml
action: speicherwacht.report
data:
  config_entry: <choose the entry>
  start: "2025-01-01 00:00:00"
  end: "2026-01-01 00:00:00"
```

- **Without a start:** 1 January of the current year; **without an end:** now. Without both, the report gives the figures of "Efficiency year" and "Full cycles year". Times without a time zone are the local time of your Home Assistant.
- **Energy, efficiency and full cycles** count whole days only, which begin and end within the period; the current day up to the latest hour when the period reaches now. As for the sensors, rest days do not count into the efficiency, but into energy and full cycles.
- **Rest loss** is the mean over all rest hours of the period, **capacity (estimated)** the median of the latest ten discharges from full to empty within it (with the same thresholds as the sensors).
- The report works from the statistics Speicherwacht read last (hourly, `data_until`). It needs the recorder and answers once Speicherwacht has calculated after the start (about a minute).

Example response (made-up values); `reason` takes the same values as for the sensors:

```yaml
start: "2026-01-01T00:00:00+01:00"
end: "2026-11-02T14:20:00+01:00"
boundary: battery
capacity_kwh: 10.0
first_day: "2026-01-01"
last_day: "2026-11-02"
days: 306
data_until: "2026-11-02T14:00:00+01:00"
charged_kwh: 2210.45
discharged_kwh: 2051.3
full_cycles: 205.1
efficiency:
  percent: 93.1
  charged_kwh: 2198.7
  discharged_kwh: 2047.9
  stored_change_kwh: -0.6
  operating_days: 291
  rest_days: 15
  rest_loss_kwh: 4.8
  days_without_soc: 0
  incomplete_days: 0
  implausible_days: 0
  reason: null
rest_loss:
  watts: 12
  rest_hours: 1840
  raw_watts: 12.4
  reason: null
capacity_estimate:
  kwh: 9.42
  share_of_data_sheet_percent: 94.2
  samples: 10
  reason: null
hours_implausible:
  count: 0
  hours: []
months:
  - month: "2026-01"
    charged_kwh: 98.2
    discharged_kwh: 88.9
    full_cycles: 8.9
    efficiency_percent: 89.6
    efficiency_operating_days: 24
    efficiency_rest_days: 7
    efficiency_reason: null
  # … one entry per month
```

## Health check

Three problem sensors (on = conspicuous, unknown = not enough data yet, reason in the attribute `reason`) and one repair issue. They tell *what* stands out, not *why* – no expert diagnosis.

| Entity | On when … |
| --- | --- |
| Efficiency below last year | the efficiency of the last 30 days is at least 3 percentage points below the same 30 days a year before (compared with last year because efficiency follows the season). The rest loss is taken out on both sides: in winter the battery charges little, and the same own consumption pushes the efficiency down although the battery is no worse |
| Capacity low | the estimated capacity is below 80 % of the data sheet (end of life in the field) or 10 points below the estimate a year ago (2–3 points a year are normal) |
| Rest loss high | the rest loss is above 64 W (highest standby in the HTW Berlin lab test) or at least 50 % and 10 W above the same days a year before |

**Repair issue "Counters and state of charge disagree":** over the last day the state of charge moved a lot and the counters did not – or the other way round. Usually a counter is stuck, the state of charge is frozen or an entity is mapped wrongly.

The comparisons with last year need a year of long-term statistics; until then these checks are unknown. Rules, sources and thresholds: [docs/GESUNDHEITSCHECK.md](docs/GESUNDHEITSCHECK.md) (German).

## Notifications

A blueprint reports when a check of the health check turns conspicuous: in the Home Assistant bell and, optionally, also on the phone, to Telegram or another service, with the finding in words, such as "Home battery Efficiency below last year: last 30 days 88.4 % instead of 92.0 % last year (3.6 points less without rest loss)", "Home battery Capacity low: estimated 7.6 kWh, 76 % of the data sheet (limit 80 %)" or "Home battery Rest loss high: 31 W instead of 12 W in the same 30 days last year". With more than one battery, the title names it ("Speicherwacht · Home battery: conspicuous"), otherwise just "Speicherwacht: conspicuous". The message comes in German or English.

[![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fspeicherwacht%2Fintegration%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fspeicherwacht%2Fbefund_melden.yaml)

- **Checks:** the problem binary sensors of one or more batteries (Efficiency below last year, Capacity low, Rest loss high). Data errors such as missing sources are reported by Speicherwacht as repair issues anyway.
- **Phone:** a phone with the Home Assistant app; leave empty for the bell only.
- **Language** of the message: German or English.
- **More actions** (collapsed): run with the finished text, by the same rules as the phone; `{{ title }}` and `{{ message }}` are ready to use. For Telegram: *Add action*, search for "Telegram", pick "Send message", with the text `{{ title }}: {{ message }}`, in YAML:

  ```yaml
  - action: telegram_bot.send_message
    data:
      message: "{{ title }}: {{ message }}"
  ```

  The field **Also send to** for an action such as `notify.mobile_app_my_phone` is there too.

The phone and the more actions only get a change from fine to conspicuous, and only if the check was fine for at least a day before. Speicherwacht recalculates every hour; a value right at a limit can make a check switch back and forth, and that should not send a message every hour. The bell shows every change, including "fine again". After a restart the checks are unknown at first and judged again shortly after: a finding that persists is back in the bell, but not sent to the phone again.

## How it calculates

- **Basis** are the hourly values of the long-term statistics. Speicherwacht reads the counter reading per hour and handles steps back, counter restarts and outliers itself (some integrations report counters without a reset marker or briefly a wrong value).
- **Implausible hours:** if a counter rises in one hour by more than the battery can charge or discharge (twice the capacity per hour × 1.5 + 1 kWh), Speicherwacht rejects the reading – for example when a source briefly reports Wh as kWh (107 → 109,851.5 → 110.1). If the counter then falls back to at least the old value, Speicherwacht books the real increase in the hour of the fall back: the day counts in full, only rest loss and capacity leave these hours out. If it falls lower (a lifetime counter starting anew) or does not come back within a day, the energy of these hours is unknown: Speicherwacht leaves them out of rest loss and capacity, and their days out of the efficiency (attribute `implausible_days`); the full cycles miss their energy. The action "Report" lists them under `hours_implausible` (count and the first five), so does the diagnostics file.
- **Correction by the state of charge:** efficiency = (discharge + Δstate of charge × capacity) / charge. This is **an approximation of its own**: test benches such as the HTW Berlin storage inspection measure only between equal states of charge (full → empty → full). Over a month or a year the difference stays small (below 1 %) because the throughput is many capacities; single days vary more.
- **Rest day:** charge and discharge each below 5 % of the capacity.
- **Rest loss:** drop of the state of charge in hours without noteworthy charging or discharging, at least three hours in a row.
- **Capacity (estimated):** only from discharges from at least 90 % to at most 15 % state of charge without charging in between. Smaller swings do not count: the state of charge is calculated by the battery management, and they would only return its own assumption.
- **Full cycles** count the energy discharged, as warranties do.

Sources and reasons: [docs/ENTWICKLUNG.md](docs/ENTWICKLUNG.md) (German), section 3.

## Limits

- Speicherwacht is **an orientation, not an expert diagnosis**. It works with the counters of your inverter or battery – if they are inaccurate, so are the results.
- The state of charge of LFP batteries is a calculated value and may jump (e.g. during a calibration charge). A jump at a month boundary shifts that month's efficiency a little.
- A lab battery efficiency (DC) of current home batteries is around 95–97 %. In daily use values are lower: partial load, the battery management's own consumption and rest phases cost energy. AC values ("whole storage") also include the conversion losses.
- The estimated capacity scatters. For LFP batteries a field study of RWTH Aachen (Figgener et al. 2024) reports about ±8 percentage points for a more refined method. Watch the trend over months, not a single value.
- **No money:** Speicherwacht works with energy only. What the battery saves in euros and when it pays for itself is calculated by [Tarifwacht](https://github.com/tarifwacht/integration) under *PV and battery*, with your tariff prices per quarter hour.

## Troubleshooting

- **Repair issue "entity missing", "source not available" or "unexpected unit":** check the source integration or choose other entities under *Reconfigure*. The issues disappear by themselves.
- **Repair issue "own sensor as source":** an entry uses a sensor of Speicherwacht itself as a source (possible up to 0.1.3, usually an efficiency as state of charge) and would read its own results. Speicherwacht does not read such a state of charge; efficiency, rest loss and capacity stay unknown. Under *Speicherwacht → ⋮ → Reconfigure* choose the state of charge of the storage; Speicherwacht then calculates everything anew.
- **Source renamed** (entity ID changed, also via "Recreate entity IDs"): since 0.1.1 Speicherwacht follows the new ID itself and reloads the entry shortly after; no need to *Reconfigure*. The history is kept because Home Assistant renames the statistics too. Only a deleted entity reports "entity missing".
- **Repair issue "Counter starts anew every day" or the "day counter" warning in the setup:** a counter fell back at the same time of day on several days, like an "energy today" counter. Speicherwacht needs total (lifetime) counters; choose the matching one under *Reconfigure*. If it is a total counter after all, ignore the notice or submit the setup again unchanged.
- **All values stay unknown:** do the counters and the state of charge have long-term statistics? *Tools → Statistics* (before 2026.8: Developer tools) shows it. Without a state class there are none.
- **Efficiency above 100 %:** usually the charge and discharge counters measure at different places, energy enters the battery past the charge counter (say PV straight into the battery of a DC-coupled balcony storage), or the state of charge is mapped wrongly.
- **Rest loss unknown with `soc_rose_at_rest`:** in hours without charging and discharging the state of charge rose. Then something charges past the charge counter (see above) or the state of charge drifts. Up to one step of the state of charge (1 %) over all rest hours Speicherwacht shows 0 W, as that can be rounding. The health check "Rest loss high" stays unknown then.
- **Report for a bug report:** button on the device under *Diagnostic*, see [Reporting issues](#reporting-issues). **Diagnostics file:** Devices & services → Speicherwacht → ⋮ → *Download diagnostics*; it also lists the values the counter module rejected.

## Privacy

Speicherwacht fetches nothing from the internet and sends nothing. The diagnostics file contains energy sums and the states of your source entities – check it before sharing. For a bug report the shorter [report for a bug report](#reporting-issues) is usually enough.

## Removal

Devices & services → Speicherwacht → ⋮ → *Delete*. Speicherwacht creates no files; the long-term statistics of its own sensors stay in the recorder until you delete them under *Tools → Statistics*. Then uninstall it in the Marketplace (before 2026.11: remove it in HACS).

## Reporting issues

Questions, ideas and experiences are welcome in the [Discussions](https://github.com/speicherwacht/integration/discussions). For bugs:

[Open an issue](https://github.com/speicherwacht/integration/issues/new/choose) with the battery model, the integration and the **report for a bug report**: press *Devices & services → Speicherwacht → device of the storage → Diagnostic → Report for a bug report* (not to be confused with the action "Report"). The report shows up as a notification (bell at the bottom left) to copy. It holds the versions, the mapping by role (integration, unit, classes and state of the charge counter, discharge counter and state of charge), capacity, balance boundary and warranted throughput, the template, how many hours of statistics there are and which counter readings were rejected, which sensors are unknown and why, and open repair issues. Entity ids, names and areas are not in it. Still read it before sharing and delete what you would rather not show. Please report security issues privately, see [SECURITY.md](https://github.com/speicherwacht/integration/blob/main/SECURITY.md).

### What is in the diagnostics file?

If the report is not enough, the issue will ask for the diagnostics file (*⋮ → Download diagnostics*). It is more detailed, and not all of it comes from Speicherwacht:

- **From Home Assistant** (every integration gets this header, Speicherwacht cannot change it): version and installation type, operating system, time zone and under `custom_components` the list of **all** installed custom integrations with versions. You may delete these blocks before uploading; they are not needed.
- **From Speicherwacht** (under `data`): the settings of the entry including the name you gave it and the entity ids of the sources, their current states (that is, counter readings and state of charge), number and span of the hours from the statistics, the latest readings the counter module rejected with their time, and all figures with their energy sums. Speicherwacht replaces nothing with made-up values; you may change names or entity ids you would rather not show before uploading.

If you would rather not share the file publicly, that is fine: the report and the specific details asked for in the issue are usually enough.

Pull requests are welcome, see [CONTRIBUTING.md](https://github.com/speicherwacht/integration/blob/main/CONTRIBUTING.md) (with an English summary at the end).

## Related projects

- [Marstek Capacity Monitor](https://github.com/satscan1/marstek-capacity-monitor): capacity measurement, cycles and SoC drift for Marstek batteries. For Marstek it goes deeper than Speicherwacht.
- [battery_sim](https://github.com/hif2k1/battery_sim): simulates what a battery would bring – for the time before buying one.
- [Tarifwacht](https://github.com/tarifwacht/integration), sister integration: the action [Simulate battery](https://github.com/tarifwacht/integration#simulate-a-battery-would-a-battery-pay) works out on your metered hours of the past what a battery of a given size would have saved under each tariff, without sensors kept in stock.
- Many vendor integrations (Zendure, Anker SOLIX, Marstek) show their own efficiencies, mostly discharge / charge without a correction by the state of charge.

## Sister integrations

By the same author and built the same way: set up in the UI, in German and English, gentle on SD cards.

- **Energy**
  - [Einspeisewacht](https://github.com/einspeisewacht/integration) – what negative electricity prices cost your PV feed-in (German EEG § 51) · [demo](https://einspeisewacht.github.io/integration/?lang=en)
  - [Tarifwacht](https://github.com/tarifwacht/integration) – what your grid consumption would have cost with other tariffs, including dynamic ones and Modul 3 · [demo](https://tarifwacht.github.io/integration/?lang=en)
  - [Wärmewacht](https://github.com/waermewacht/integration) – performance factors and health check for your heat pump · [demo](https://waermewacht.github.io/integration/?lang=en)
- **Everyday**
  - [Eilwacht](https://github.com/eilwacht/integration) – Tagesschau breaking news and regional news as automation triggers (German) · [demo](https://eilwacht.github.io/integration/?lang=en)
  - [Streckenwacht](https://github.com/streckenwacht/integration) – roadworks, closures and traffic jams on your own routes (Germany, Luxembourg) · [demo](https://streckenwacht.github.io/integration/?lang=en)

## License

MIT, see [LICENSE](LICENSE).
