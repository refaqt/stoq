# Greasing the THK SSR15XV block through tubes

This page is for whoever builds a machine with the THK block `SSR15XV1UU` on the rail `SSR15X-418LY`.
It explains how to grease the block by hand from one place, through plastic tubes, without a
grease gun on every block.

Each answer says where it comes from: a page of THK catalogue 515-3E (committed in
[`datasheets/`](datasheets/)), another catalogue, or a web page. Where no source gives the answer,
the page says **ask THK** or **check**.

## Short answer

| Question | Answer |
| --- | --- |
| Which grease? | A THK grease, for example **AFB-LF** (the factory fill) or **AFA**. Use one grease only; never mix two. |
| Can it flow through a tube? | Yes, over short lengths. THK greases are stiff (NLGI 2–3). Keep tubes short and fill them before you connect them. |
| What is in the block now? | Grease nipple **PB1021B**. It is a **drive-in nipple**: a smooth Ø4 mm pin pressed into a Ø4 mm hole. It has **no thread**. |
| What goes in its place? | Indunorm's **Adapter-PB1021-M5** in the nipple hole, and an **M5** tube fitting in the adapter: **Schmieranschluss-M5-W** (90°) or **-M5-G** (straight), for 4 mm plastic tube. Indunorm's catalogue marks the adapter as made for these fittings (page 10). |
| THK fittings or general ones? | THK sells none this small. Use a lubrication fitting from another brand (Indunorm, HIWIN). |
| Which pump? | For a few blocks: a **grease-nipple manifold** fed with a grease gun, or a small **hand-lever pump with a progressive distributor**. |
| How does the tube connect at the pump end? | With a threaded fitting that clamps the tube: a compression fitting or a push-in fitting rated for grease. Never a tube pushed over a spout. |
| How do I know the block is full? | You cannot see it. Give a fixed amount: **0.25 g per refill** for an SSR15V block, in at least four portions, moving the block between them (Indunorm manual for THK). |
| Why seals on both ends (UU)? | UU means **end seals**, not lubrication units. A block moves both ways, so dirt can enter at both ends. The grease from one nipple reaches the whole block. |

## 1. Which grease or oil

**What it means.** THK fills the block with grease at the factory. You add the same grease at
intervals. Oil also works, but THK warns that oil may not reach every raceway when the block is not
horizontal (catalogue 515-3E, page A1-635, rule 11).

**The rules from THK** (catalogue page A1-635, shown below):

- Do not mix different greases, even greases with the same thickener (rule 2).
- Grease about every 100 km of travel, or every three to six months. Set the final interval and
  amount on the real machine (rule 9).
- Run the block a few times after greasing. The friction is higher until the grease spreads (rule 6).

![THK catalogue 515-3E, page A1-635: lubrication rules](datasheets/lubrication/a1-635-lubrication-precautions.png)

**THK greases** (THK catalogue chapter A24; one sheet per grease):

| Grease | Base oil | Thickener | Worked penetration | About NLGI | Sheet |
| --- | --- | --- | --- | --- | --- |
| AFB-LF (THK standard) | mineral | lithium | 193 | 3–4 | [en_a24_009.pdf](https://tech.thk.com/en/products/pdf/en_a24_009.pdf) |
| AFA | synthetic | urea | 261 | 2–3 | [en_a24_007.pdf](https://tech.thk.com/en/products/pdf/en_a24_007.pdf) |
| AFC | synthetic | urea | 269 | 2 | [en_a24_011.pdf](https://tech.thk.com/en/products/pdf/en_a24_011.pdf) |
| AFE-CA | synthetic | urea | 260 | 2–3 | [en_a24_013.pdf](https://tech.thk.com/en/products/pdf/en_a24_013.pdf) |

The NLGI number (how stiff a grease is) is not in the sheets. It comes from the worked
penetration and THK's own table (NLGI 2 = 265–295, NLGI 3 = 220–250, NLGI 00 = 400–430):
[en_a24_037.pdf](https://tech.thk.com/en/products/pdf/en_a24_037.pdf).
THK sells these greases in 70 g and 400 g bellows cartridges and 16 kg cans:
[THK original grease](https://www.thk.com/eu/en/products/accessories_for_lubrication/thk_original_grease)
([photo](https://www.thk.com/eu/assets/images/products/thk_original_grease_afb-lf_grease.png)).

The Indunorm manual for THK guides says the same about mixing: never mix a grease on mineral oil with
a grease on synthetic oil. So AFB-LF (mineral) and AFA or AFC (synthetic) must not meet in one block
([Indunorm, Einbau- und Wartungsanleitung, page 9](https://www.indunorm.eu/fileadmin/pdf/produkte/einbau_und_wartungsanleitung_de/E_W_Linearfuehrungen_Kugelkette_2017_DE.pdf), in German).

**Does it flow through a tube?** A stiff grease moves through a 4 mm tube, but the pressure loss is
high and grows with length and with cold. THK gives no tube length. Lubrication system makers
use soft grease (NLGI 000 or 00) for single-line systems, and up to NLGI 2 for progressive
distributors ([SKF/Vogel centralised lubrication catalogue](https://www.forum.linuxcnc.org/media/kunena/attachments/34280/Vogel_centralized_lubrication_systems_7457234.pdf)).

**What to do.**

- Keep the grease that is in the block: AFB-LF. If you change to a soft line grease, ask THK whether it
  mixes with AFB-LF.
- Keep each tube short: under 1 m is a sensible start. **Check** on the real machine that grease
  comes out at the block end of each tube before you connect it.

## 2. What is in the block now

The `SSR15XV` block has one grease nipple, type **PB1021B**, in the end plate (catalogue page
A1-114). The block also has a pilot hole for a nipple on the side: Ø3 mm, at e0 = 4.5 mm and
f0 = 2.7 mm. THK can fit the nipple there.

![THK catalogue 515-3E, page A1-114: SSR-XV block with grease nipple PB1021B](datasheets/lubrication/a1-114-ssr15xv-grease-nipple.png)

**PB1021B has no thread.** THK's drawing shows a smooth pin of Ø4 mm and 4.5 mm long, a collar of
Ø7.5 mm and a head of Ø6 mm. The pin is pressed into a Ø4 mm hole in the end plate. The collar and
the head stick out 5.5 mm from the block (THK sheet A24-36,
[en_a24_035.pdf](https://tech.thk.com/en/products/pdf/en_a24_035.pdf); E = 5.5 mm on catalogue
page A1-115). The nipple axis is N = 4.5 mm under the block top (pages A1-114 and A1-115). Indunorm, a German THK
distributor, calls it a "drive-in nipple 4 mm" (Eintreibnippel 4mm).

![THK sheet A24-36: drive-in nipples PB107 (Ø3 pin) and PB1021B (Ø4 pin)](datasheets/lubrication/a24-036-drive-in-nipples.png)

Two things follow:

- **A normal grease gun does not fit it.** You need THK's MG70 gun with nozzle type N
  ([THK grease gun](https://www.thk.com/eu/en/products/accessories_for_lubrication/lubrication_equipment/grease_gun_unit)),
  or an adapter tube for a DIN grease gun with a 4 mm mouthpiece (Indunorm "Adapterrohr" with
  "Austauschmundstück für Eintreibnippel 4mm (PB1021)", accessories catalogue page 13).
- **A tube fitting cannot simply screw in.** It needs an adapter: see section 3.

**Not the same with a LaCS scraper.** With the laminated contact scraper LaCS fitted, the nipple
sits on the LaCS and is type **PB107**: a Ø3 mm drive-in pin (catalogue page A1-578, and the
drawing above). Our block `SSR15XV1UU` has no LaCS.

![THK catalogue 515-3E, page A1-578: grease nipple types with LaCS](datasheets/lubrication/a1-578-grease-nipple-with-lacs.png)

**Tell THK where you want the port.** THK asks to be told the mounting orientation and where the
nipple or tube fitting must go, at order time (catalogue pages A1-14 and A1-633). When a QZ
lubricator is fitted, THK fits no nipple (A1-114, notes).

## 3. What goes into the block in place of the nipple

### Indunorm Schmieranschluss-M5-W: yes, it is meant for this block

Indunorm's accessories catalogue lists lubrication fittings for 4 mm plastic tube
("Schmieranschluss für Kunststoffschlauch"), straight (`-G`) and angled 90° (`-W`). It says the M5
size is "suitable for PB1021B, for example HSR15, SR15, NSR15, CSR15, HCR12, HCR15"
([Indunorm Zubehör catalogue 2014, pages 11–12](https://www.indunorm.eu/fileadmin/pdf/produkte/kataloge_indunorm_de/Zubehoer_2014_DE.pdf),
in German). Our SSR15XV also uses PB1021B, so the same fitting applies.

| Indunorm article | Thread | Tube | Bore | Height H | Body Ø | Spanner |
| --- | --- | --- | --- | --- | --- | --- |
| Adapter-PB1021-M5 (page 10) | Ø4 pin → M5 internal | – | 2 mm | length 18 mm: pin 7 mm, body 11 mm | 8 mm | – |
| Schmieranschluss-M5-W (90°) | M5 | 4 mm | 2.4 mm | 13.5 mm (thread 3.5 mm) | 8.5 mm | 8 mm |
| Schmieranschluss-M5-G (straight) | M5 | 4 mm | 2.4 mm | length 16 mm (thread 3.5 mm) | 8 mm | 8 mm |
| Kunststoffschlauch-4x0,75 | – | 4 × 0.75 mm | – | – | – | – |

**An M5 fitting in a Ø4 mm hole: use the adapter.** The block has a smooth Ø4 mm hole, and the
fitting has an M5 thread. Indunorm's answer is in its own catalogue. On page 10 the
**Adapter-PB1021-M5** carries a star, and the footnote reads "\* Für Schmieranschluss für
Kunststoffschlauch (S.11-12)": the adapter is made for the tube fittings on pages 11 and 12.

- The adapter has a Ø4 mm pin, 7 mm long, that goes into the nipple hole in the place of the
  nipple. Its body is Ø8 mm and 11 mm long, with an M5 internal thread for the fitting.
- So the fitting sits 11 mm out from the end face of the block. The THK nipple sticks out 5.5 mm.
- For the smaller PB107 nipple, page 11 says the M3 fitting "must be glued in" ("muss eingeklebt
  werden"). The catalogue says nothing like that for M5.

A second way exists: THK's own M5×0.8 nipples "can be used with products that use Grease Nipple
Model PB1021B as standard. Contact THK if desired"
([THK grease nipple page](https://www.thk.com/eu/en/products/accessories_for_lubrication/accessories_for_lubrication/grease_nipple)).
This needs an M5 thread in the end plate. Do not tap the end plate yourself without THK's answer:
chips must not enter the block.

**Not confirmed: how deep the pin goes in.** The adapter pin is 7 mm long, the THK nipple pin
4.5 mm. Whether the hole in the SSR15XV end plate takes the full 7 mm, and how the adapter is held
(pressed in like the nipple, or glued), is not in the catalogue. Ask Indunorm.

**Our own model.** STOQ has our own model of the adapter, drawn from page 10:
[`modules/indunorm/modules/grease-nipple-adapter`](../../indunorm/modules/grease-nipple-adapter).
The SSR15XV block model has a frame `IF_lube_port` at the nipple hole, so the adapter can be
joined to it. The THK block model still holds its own nipple, so in an assembly the nipple and the
adapter overlap.

**Check the space.** Indunorm warns that on small blocks the fittings stick out above the top of
the block. The adapter is Ø8 mm, and its axis is 4.5 mm under the block top, so its top stays
0.5 mm under the block top. The M5-W is 13.5 mm high and 8.5 mm across. Check in CAD that the adapter,
the fitting and the tube clear the carriage plate and the end of the stroke.

**Our own model of the straight fitting.** STOQ also has our own model of the
Schmieranschluss-M5-G, drawn from page 11:
[`modules/indunorm/modules/push-in-lube-fitting`](../../indunorm/modules/push-in-lube-fitting).
The table gives the overall length, the thread, the diameters and the hex. The lengths of the hex,
the flange and the release collar are estimates from the drawing.

**Our own model of the angled fitting.** STOQ also has our own model of the
Schmieranschluss-M5-W, drawn from page 12:
[`modules/indunorm/modules/angled-push-in-lube-fitting`](../../indunorm/modules/angled-push-in-lube-fitting).
In the drawing, H (13.5 mm) runs from the thread end to the tube axis. So the tube axis is 10 mm
above the seat face. The tube leaves at 90° to the thread. L (15.5 mm) runs from the thread axis to
the end of the release ring. The sizes of the flange, the hex, the bend, the cone and the release
ring are estimates from the drawing.

**When the adapter is too long.** The Adapter-PB1021-M5 adds 11 mm in front of the block, and the
fitting comes on top of that. If there is no room in front of the block, a machine can use its own
angled part instead: a Ø4 pin in the nipple hole and an M5 hole on the side, for the straight
M5-G. That part is designed in the machine, not here, because STOQ holds only bought parts.

**Where to buy.** Indunorm's shop was down for maintenance on 2026-12-02. Order through Indunorm
Bewegungstechnik ([indunorm.eu](https://www.indunorm.eu/produkte/thk-linearfuehrungen)) with the
article names above.

### Other brands with M5 fittings for 4 mm tube

These screw into the Adapter-PB1021-M5, or into an M5 thread from THK (see above):

| Part | Thread → tube | Made for | Link |
| --- | --- | --- | --- |
| HIWIN 20-000439 push-in fitting, straight | M5×0.8 → Ø4 mm | linear guide lubrication | [hiwin.de](https://www.hiwin.de/en/Products/Linear-guideways/Linear-guideway-accessories/Lubrication-fittings/Push-in-fittings/Push-in-fitting-straight-4-M5x0%2C8/p/20-000439) |
| HIWIN 20-000465 push-in fitting, 90° | M5×0.8 → Ø4 mm | linear guide lubrication | [hiwin.de](https://www.hiwin.de/en/Products/Linear-guideways/Linear-guideway-accessories/Lubrication-fittings/Push-in-fittings/Push-in-fitting-angled-4-M5x0,8/p/20-000465) |
| SKF fittings for lubrication systems | many | tube 2–10 mm, grease up to NLGI 2 | [SKF catalogue 2026](https://cdn.skfmediahub.skf.com/api/public/0901d1968005021c/pdf_preview_medium/0901d1968005021c_pdf_preview_medium.pdf) |

THK's own tube fittings (LF, SF and LD series) have threads Rc1/8, M6×0.75, M6×1 and M8×1. None fits
the SSR15 ([en_a24_034.pdf](https://tech.thk.com/en/products/pdf/en_a24_034.pdf)).

**Choose a fitting made for grease.** A pneumatic push-in fitting looks the same, but it is rated
for about 10 bar of air. A grease gun builds a far higher pressure. **Check** the pressure rating
on the data sheet of the fitting you choose.

## 4. Which pump

Two set-ups fit a machine with a few blocks.

**A. A grease-nipple manifold (simplest).** A small plate or block on the machine frame holds one
grease nipple per block. A tube runs from each nipple to one block. You grease each nipple with a
grease gun and count the shots per block. With a manifold you can use normal DIN grease nipples
(DIN 71412) at the plate, so a normal grease gun fits there.

**B. A hand-lever pump with a progressive distributor.** One pump stroke pushes grease into a
distributor. The distributor splits it into equal, fixed amounts, one outlet per block. If one
outlet blocks, the whole distributor stops, so you notice it at the lever. Examples:

| Pump | Type | Link |
| --- | --- | --- |
| DropsA AI-H | hand lever, 3 cm³ per stroke, progressive systems | [dropsa.com](https://www.dropsa.com/en/product-catalogue/manual-pump/ai-single-piston-pump) |
| Bijur Delimon L100P | manual grease pump, progressive systems | [directindustry](https://directindustry.com/prod/bijur-delimon-international/product-9032-1228841.html) |
| Bijur Delimon VB-B | hand lever, 1–4 l, grease or soft grease | [directindustry](https://directindustry.com/prod/bijur-delimon-international/product-9032-2481809.html) |
| SKF HJ 2 | hand lever, up to NLGI 3, 300 bar | [directindustry](https://www.directindustry.com/prod/skf-lincoln-automatic-lubrication-systems/product-19860-2465961.html) |
| Lincoln HP-500W with SSV distributor | hand pump and progressive divider | [manual](https://www.manualslib.de/manual/712075/Lincoln-Industrial-Hp-500W.html?page=5) |

**Recommendation.** Start with **A**. It is cheap, and you see each block's shots. Move to **B**
when the machine has more blocks or when an operator, not an engineer, does the greasing. One SSR15
block needs only 0.25 g per refill (section 6). A pump stroke of 3 cm³ is about ten times that, so
a progressive distributor must have very small outlets: **check** the smallest outlet volume with
the maker.

## 5. How the tube connects, at both ends

A tube is never just pushed onto a pump or a gun. At **each end** a fitting is screwed into a
threaded port, and the fitting grips the tube. Grease pressure then pushes against the fitting
body, not against the tube.

```text
 Set-up A                                   Set-up B
 grease gun (nozzle on DIN nipple)          hand-lever pump
      │                                           │ outlet port (thread: see pump data sheet)
 manifold: DIN nipple ─ body ─ tube fitting progressive distributor: outlet ─ tube fitting
      │ tube 4 × 0.75 mm                          │ tube 4 × 0.75 mm
      ▼                                           ▼
 block: Indunorm Adapter-PB1021-M5 in place of the PB1021B nipple,
        with Schmieranschluss-M5-W (or -M5-G) screwed into it
```

**Two kinds of fitting grip a tube:**

- **Push-in fitting.** You push the tube in; a ring of teeth bites into it, and an O-ring seals it.
  To release it, you press the collar. The Indunorm and HIWIN fittings above work this way.
- **Compression fitting.** A support sleeve ("Einsteckhülse") goes inside the tube end, so the
  plastic cannot collapse. A cone ring ("Kegelring") and a union nut ("Überwurfschraube", M8×1 on
  Indunorm's SV4 fittings) clamp the tube. Indunorm's mounting rule: tighten the nut by hand,
  then 2½ more turns (Indunorm Zubehör catalogue, pages 6–8). This grip is the strongest. Pumps and
  distributors often use it.

**Will the pressure push the tube out?** Not if the fitting is rated for the pressure and the tube
is the size and material the maker names. A grease gun can build a much higher pressure than the
fitting can hold, so:

- Use fittings and tube rated for grease, and read their pressure rating.
- One supplier of lubrication accessories warns: above 100 bar, never use plastic tube; use a
  reinforced hose ([tankundlager.com, accessories](https://www.tankundlager.com/en/Lubrication-Systems/Accessories-for-Lubrication-Systems/?p=5)).
  With a hand gun, pump slowly and stop when you feel resistance rise.
- Push the tube in to the stop. Cut it square with a tube cutter, not with pliers.

**Before you connect a tube to the block:** fill the tube with grease from the pump end until grease
comes out. A tube of 4 × 0.75 mm has a bore of 2.5 mm and holds about 5 cm³ of grease per metre.
That is about 4.4 g, or about 18 refills of an SSR15 block. An empty tube means many shots with nothing
reaching the block.

**Route the tube** with a loop or in a cable chain, because it moves with the block. It must not
kink or rub.

## 6. How to know the block is full

You cannot see it through a tube. So **give a known amount**, not "until it looks full".

**Amount** (Indunorm installation and maintenance manual for THK ball-cage guides, 2017, pages 9–10,
in German):

| | SSR15V block | SSR15W block |
| --- | --- | --- |
| Refill per block | 0.25 g | 0.50 g |
| First fill per block | 2–3 × refill: 0.5–0.75 g | 2–3 × refill: 1.0–1.5 g |

The manual names the SSR15V, the model before the SSR15XV. The block size is the same, but **check
with THK** that 0.25 g holds for the SSR15XV.

**How** (same manual, and THK):

- Give the amount in **at least four portions**.
- After every second stroke of the grease gun, move the block further than its own length.
- THK: give one or two shots, then move the block over a stroke of about five times its length;
  repeat until grease covers the whole raceway
  ([THK LM Guide manual, page 20](https://www.manualslib.com/manual/2060219/Thk-Lm-Guide.html?page=20)).

**Weigh one shot.** Shoot ten shots of your gun onto a scale and divide by ten. Then you know how
many shots make 0.25 g.

**What you can see.** A thin ring of fresh grease at the seal lips and on the rail after a few
strokes shows the block has grease. Grease that comes out of the seals in lumps means too much.

**Interval.** THK: about every 100 km of travel, or three to six months
([THK FAQ 0041](https://www.thk.com/eu/en/products/faq/lm_guide/-/0041/modal.html)). The 2017 Indunorm
manual says about 1000 km under normal conditions. Follow THK until the real machine shows otherwise.

## 7. An angled fitting straight into the block

**Indunorm Schmieranschluss-M5-W**: 90°, M5, for 4 mm plastic tube, listed by Indunorm for blocks
with nipple PB1021B (section 3). The HIWIN 20-000465 is a second choice with the same M5×0.8 thread.

Both screw into the Adapter-PB1021-M5 (section 3). The 90° body must clear the rail, the end seal
and the carriage plate: **check** in CAD before you order.

## 8. Why seals on both ends (UU)?

In THK part numbers, **UU** means **"with end seal"** (catalogue page A1-561). It is not a
lubrication unit. An end seal is a rubber lip at each end of the block that wipes the rail.

- **Seals on both ends**, because the block moves in both directions. Each end leads in one
  direction, and dirt can enter at either end. The seals also keep the grease inside the block.
- **Grease on one end only**, because one nipple is enough. Inside the end plate, channels lead the
  grease to all ball rows. The balls then carry the grease around their whole loop, through both end
  plates. That is why you must move the block between shots.
- Stronger seal options (SS, DD, ZZ, KK) add side seals, double seals and metal scrapers. They are
  for dirty places (catalogue page A1-561).

If you meant the **QZ lubricator**: this is an oil-filled felt unit that THK fits on each end of the
block. A block with QZ gets no grease nipple (catalogue page A1-114).

## 9. A QZ lubricator on one end

A **QZ lubricator** is a case of oil-soaked fibre. It feeds a small amount of oil to the rail
raceway (catalogue page A1-589). It does not replace the grease: THK says to use it together with
normal greasing (page A1-637).

- **Length.** The SSR15XV is 40.3 mm long with UU (page A1-114) and 59.3 mm with QZUU, which has
  a QZ on both ends (page A1-592). So **one QZ adds 9.5 mm**.
- **One end only.** The symbol QZ in the part number puts a QZ on both ends. A QZ on one end only
  is a special order: ask THK for the order code.
- **Grease port.** THK fits no grease nipple when there is a QZ (pages A1-114 and A1-589). The
  catalogue route is a side nipple in the end plate (pilot holes D0, page A1-115). THK said by
  phone on 2026-12-11 that the grease port may also go straight through the QZ into the normal
  nipple hole. Ask THK to confirm this in writing with the order.
- **Model.** [`../modules/qz-lubricator/`](../modules/qz-lubricator/) holds our own model of one
  QZ for the SSR15X. Its length is from the catalogue. Its outline is our estimate: the catalogue
  has no drawing of it. It has a Ø4 hole on the nipple axis for a port through the QZ. Frame
  `IF_block` goes on the block frame `IF_lube_port`; frame `IF_lube_port` on its outer face takes
  the part that went into the nipple hole. That part needs a pin 9.5 mm longer.
- **Why not a stretched THK model.** The THK block models are CC BY-ND 4.0. A block stretched by
  9.5 mm would be an adaptation, which we may not share. So the block model stays as THK made it,
  and the QZ is a separate part.

## Videos

| Video | What it shows |
| --- | --- |
| [Pumping grease into a linear guide block](https://www.youtube.com/watch?v=WvIZuqDK6lM) (SHAFTTECH) | grease going into a block |
| [Greasing HGR15 rails with a mini grease gun](https://www.youtube.com/watch?v=ccsnIOzvoWI) (CNC3D) | size-15 block, small gun, shots and strokes |
| [How to lubricate CNC router bearing blocks](https://www.youtube.com/watch?v=tgkg0y_U_Us) (Avid CNC) | routine greasing on a machine |
| [Grease gun MG70 THK](https://www.youtube.com/watch?v=ilzw8Idw7h0) (a reseller) | the THK gun and cartridge |
| [How SSV divider valves work](https://www.youtube.com/watch?v=pQIFwBFi42Y) (JSG Industrial Systems) | how a progressive distributor splits grease |
| [How the BEKA EP-1 progressive system works](https://www.youtube.com/watch?v=M63uJqeD1Co) (Groeneveld-BEKA) | a full progressive system |

No THK video on greasing was found.

## What to ask THK or Indunorm

1. Does the 7 mm pin of the Adapter-PB1021-M5 go fully into the nipple hole of the SSR15XV? Is it
   pressed in like the nipple, or glued? When is the longer Adapter-PB1021-M5-E used?
2. Is the refill of 0.25 g per block (SSR15V, Indunorm manual 2017) right for the SSR15XV?
3. What pressure do the Schmieranschluss-M5-W and the Adapter-PB1021-M5 hold?
4. May a soft grease (NLGI 0 or 00) for line systems be added to a block filled with AFB-LF?
5. Can THK fit the port on the side (pilot hole Ø3), or fit a tube fitting at the factory?
6. What is the order code for an SSR15XV block with a QZ on one end only? Please confirm in
   writing that the grease port may go through the QZ, and give the hole size.

THK Europe has no Belgian office. The Benelux office is in Eindhoven
([THK Europe locations](https://www.thk.com/eu/en/company/domestic_base/)).

## Sources

- THK LM Guide general catalogue 515-3E, pages A1-14, A1-114, A1-115, A1-561, A1-578, A1-589,
  A1-592, A1-633, A1-635, A1-637:
  [`datasheets/thk-lm-guide-general-catalog-515-3E.pdf`](datasheets/thk-lm-guide-general-catalog-515-3E.pdf).
  The page images in [`datasheets/lubrication/`](datasheets/lubrication/) are cut from it, and from
  THK sheet A24-36.
- THK catalogue chapter A24 (lubrication), sheets `en_a24_005` to `en_a24_037` at
  `https://tech.thk.com/en/products/pdf/`, read on 2026-12-02.
- Indunorm Bewegungstechnik, "Zubehör" catalogue 2014, pages 6–13, and "Einbau- und
  Wartungsanleitung für THK-Linearführungen mit Kugelkette", 06/2017, pages 9–10. Both in German, at
  `https://www.indunorm.eu/fileadmin/pdf/produkte/`, read on 2026-12-02. The footnote on page 10 of
  the catalogue was read on 2026-12-10. Not copied here: the catalogue's address and checksum are
  in [`modules/indunorm/vendor-index.csv`](../../indunorm/vendor-index.csv).
- The other web pages are linked where they are used, read on 2026-12-02.
