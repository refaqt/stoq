# Brands and families

One folder per brand, then one per family. Everything below is the shape the
checks expect. The full specification is
[`doqs/docs/parts-library.md`](../doqs/docs/parts-library.md).

## What is here today

| Brand | Families | What they are |
| --- | --- | --- |
| [`hiwin/`](hiwin/) | `hgr-rail`, `hgl-block`, `egr-rail`, `qeh-block` | Profile rail linear guideways (HG and EG/QE series) |
| [`thk/`](thk/) | `ssr-rail`, `ssr-xv-block` | LM Guides: SSR series profile rail and short block. Models under CC BY-ND 4.0 from CADENAS |
| [`maxwell/`](maxwell/) | `mk2-mover`, `mk2-stator`, `wjm-forcer` | Iron core linear motors |
| [`lamotion/`](lamotion/) | `abs-readhead`, `alz-scale`, `rus-et-clamp` | Absolute optical linear encoder: read head, steel tape scale and end clamps |
| [`nsk/`](nsk/) | `miniature-flanged-metric` | Miniature ball bearings with a flange, metric. Our own models, drawn from the NSK table |
| [`nbk/`](nbk/) | `slec-b` | Clamping screws with an eccentric head and a guide. Our own model, drawn from the NBK catalogue table |
| [`iso/`](iso/) | `iso-8734`, `iso-2338`, `iso-7092`, `iso-10642` | Standard parts: hardened and unhardened dowel pins, small plain washers and countersunk screws. Our own models, drawn from the sizes of the standard |
| [`generic/`](generic/) | `ndfeb-magnet-tape` | Parts sold without a brand name, named by their specification: neodymium magnet tape and the pieces we cut from it. Our own models. See [ADR-006](../docs/decisions/2026-11-05_generic-brand.md) |

All three brands are shared, so a machine that links one of these models keeps
working for anyone who clones it. We share brand files until the brand objects.
See [ADR-004](../docs/decisions/2026-10-06_share-supplier-files-until-asked.md).
Nothing written allows the sharing for any of them, so the check shows a
warning for each. The HIWIN rail and block also have our own models in
`cad/own/`, drawn from the catalogue. They are the fallback if HIWIN objects.
LAMOTION publishes no CAD file of the ALZ scale or the RUS-ET end clamps, so
those two families only have our own models.

Adding a brand, a family or a part follows
[`docs/adding-components.md`](../docs/adding-components.md).

## Brand is not supplier

The folder level is the **brand**: the name on the part, part of the part
number, unchanging for decades. HIWIN, Beckhoff, DIN.

It is **not** the supplier, which is where you buy the part. You often buy from
several at once, and that changes. No distributor and no price is recorded
here: a parts library is technical.

For a standard, the brand is the standards body: `modules/din/`.

## The family is the module. A part number is a row.

```
modules/hiwin/                      the brand
├── okh.toml                        [brand] with cad-terms and redistribute,
│                                   and a [[terms-review]] per kind of file
└── modules/hgr-rail/               the family -- THIS is the module
    ├── okh.toml                    [brand], and [[provides-interface]] where
    │                               the family has a real mechanical interface
    ├── bom/parts.csv               ONE row per orderable part number
    ├── vendor-index.csv            provenance: address, checksum, date, per file
    ├── cad/
    │   ├── parts/HGR20R500.FCStd   the document a role links
    │   ├── original/HGR20R500.step the untouched download
    │   └── own/HGR20R800.FCStd     our own model, drawn from the datasheet,
    │       own/HGR20R800.checks.csv  and the record of how it was drawn
    └── docs/datasheets/            catalogues and datasheets
```

Where a difference is a number, it is another row. Where it is architectural --
an HGR20 rail and an HGR25 rail have different bolt patterns -- it is another
family.

There is **no `cad/vendor/`** here. That folder exists in a machine repository
only to carve one directory out of the hardware licence, because the rest of
`cad/` is ours and that one is not. In a library nothing is ours, so the
carve-out moves up to the repository and the folders go back to normal.

Where a family is genuinely parametric -- a DIN 912 screw range -- add
`cad/params/` and declare `[[model]]`, instead of downloading hundreds of files.

## Naming

Brand and family folders are kebab-case: `hiwin`, `hgr-rail`, `din-912`.

Part numbers keep the brand's own casing, **verbatim**: `HGR20R500`,
`AM8113-0F20`. This is the one documented exception to kebab-case. The part
number is the string you order by and search for, and rewriting it breaks that
link. See [`doqs/docs/naming.md`](../doqs/docs/naming.md).

## Starter files

Copy these rather than writing a manifest from memory:

| Template | Copy to |
| --- | --- |
| [`doqs/templates/parts-library/brand-okh.toml`](../doqs/templates/parts-library/brand-okh.toml) | `modules/<brand>/okh.toml` |
| [`doqs/templates/parts-library/family-okh.toml`](../doqs/templates/parts-library/family-okh.toml) | `modules/<brand>/modules/<family>/okh.toml` |
| [`doqs/templates/parts-library/bom/parts.csv`](../doqs/templates/parts-library/bom/parts.csv) | `modules/<brand>/modules/<family>/bom/parts.csv` |

Do **not** copy a `LICENSE` by hand. Run `bash doqs.sh generate` from the
repository root and the licence files follow the folders you added.

The recipes -- add a brand, add a family, add a part, retire a part -- are in
[`CONTRIBUTING.md`](../CONTRIBUTING.md).
