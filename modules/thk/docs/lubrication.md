# Greasing the THK SSR15XV block through tubes

This page is for whoever builds a machine with the THK block `SSR15XV1UU` on the rail `SSR15X-418LY`.
It explains how to grease the block by hand from one place, through plastic tubes, without a
grease gun on every block.

The page answers nine questions. Each answer says where it comes from: a page of THK catalogue
515-3E (committed in [`datasheets/`](datasheets/)), or a web page. Where no source gives the answer,
the page says **ask THK** or **check**.

## Short answer

| Question | Answer |
| --- | --- |
| Which grease? | A THK grease, for example **AFB-LF** or **AFA**. Use one grease only; never mix two. |
| Can it flow through a tube? | Yes, over short lengths. THK greases are stiff (NLGI 2–3). Keep tubes short, or use a soft grease (NLGI 0/00) made for line systems, and then use only that grease. |
| Which part goes into the block? | The block has a **PB1021B** grease nipple. THK sells **M5×0.8** nipples as replacements for it, so the port is most likely **M5×0.8**. **Check** before you order fittings. |
| THK fittings or general ones? | THK sells no tube fitting this small. Use a general lubrication fitting: HIWIN sells M5×0.8 push-in fittings for 4 mm tube, straight and 90°. |
| Which pump? | For a few blocks: a **grease-nipple manifold** fed with the THK MG70 gun, or a small **hand-lever pump with a progressive distributor**. |
| How does the pump connect? | Pump → 4 mm tube → push-in fitting in the block. Each block needs its own tube. |
| How do I know the block is full? | You cannot see it through a tube. Give a fixed amount in small shots and move the block between shots. THK gives no amount for SSR15: **ask THK**. |
| An angled fitting into the block? | HIWIN 20-000465: push-in fitting, 90°, M5×0.8 to 4 mm tube. |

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

The NLGI number is not in the sheets. It comes from the worked penetration and THK's own table
(NLGI 2 = 265–295, NLGI 3 = 220–250, NLGI 00 = 400–430):
[en_a24_037.pdf](https://tech.thk.com/en/products/pdf/en_a24_037.pdf).
THK sells these greases in 70 g and 400 g bellows cartridges and 16 kg cans:
[THK original grease](https://www.thk.com/eu/en/products/accessories_for_lubrication/thk_original_grease)
([photo](https://www.thk.com/eu/assets/images/products/thk_original_grease_afb-lf_grease.png)).

**Does it flow through a tube?** A stiff grease moves through a 4 mm tube, but the pressure loss is
high and grows with length and with cold. THK gives no tube length. Lubrication system makers
use soft grease (NLGI 000 or 00) for single-line systems, and up to NLGI 2 for progressive
distributors ([SKF/Vogel centralised lubrication catalogue](https://www.forum.linuxcnc.org/media/kunena/attachments/34280/Vogel_centralized_lubrication_systems_7457234.pdf)).

**What to do.**

- Keep the THK grease that is in the block. If you change to a soft line grease, ask THK whether it
  mixes with the factory grease.
- Keep each tube short: under 1 m is a sensible start. **Check** on the real machine that grease
  comes out at the block end of each tube before you connect it.

## 2. What goes into the block

The `SSR15XV` block has one grease nipple, type **PB1021B**, in the end plate (catalogue page
A1-114). It sticks out 5.5 mm (dimension E). The block also has a pilot hole for a nipple on
the side: Ø3 mm, at e0 = 4.5 mm and f0 = 2.7 mm. THK can fit the nipple there.

![THK catalogue 515-3E, page A1-114: SSR-XV block with grease nipple PB1021B](datasheets/lubrication/a1-114-ssr15xv-grease-nipple.png)

**The thread.** THK prints no thread on the PB1021B drawing. The THK nipple sheet says the
A-M5×0.8 and B-M5×0.8 nipples "can be used with products that use Grease Nipple Model PB1021B"
([en_a24_035.pdf](https://tech.thk.com/en/products/pdf/en_a24_035.pdf),
[THK grease nipple page](https://www.thk.com/eu/en/products/accessories_for_lubrication/accessories_for_lubrication/grease_nipple)).
So the port is most likely **M5×0.8**.
**Check** this before you order fittings: screw out the nipple and measure it with a thread gauge,
or ask THK.

**Not the same with a LaCS scraper.** With the laminated contact scraper LaCS fitted, the nipple sits on
the LaCS and is type **PB107**, the M4×0.7 size (catalogue page A1-578). Our block `SSR15XV1UU`
has no LaCS.

![THK catalogue 515-3E, page A1-578: grease nipple types with LaCS](datasheets/lubrication/a1-578-grease-nipple-with-lacs.png)

**Tell THK where you want the port.** THK asks to be told the mounting orientation and where the
nipple or tube fitting must go, at order time (catalogue pages A1-14 and A1-633). When a QZ
lubricator is fitted, THK fits no nipple (A1-114, notes).

## 3. THK fittings or general fittings

THK's tube fittings (the LF, SF and LD series) have threads Rc1/8, M6×0.75, M6×1 and M8×1.
None fits an M5 or M4 port
([en_a24_034.pdf](https://tech.thk.com/en/products/pdf/en_a24_034.pdf)).

So use a general lubrication fitting. Choose one that is **made for grease**. A pneumatic push-in
fitting looks the same, but it is rated for about 10 bar of air. A grease pump can reach tens to
hundreds of bar.

| Part | Thread → tube | Made for | Link |
| --- | --- | --- | --- |
| HIWIN 20-000439 push-in fitting, straight | M5×0.8 → Ø4 mm | linear guide lubrication | [hiwin.de](https://www.hiwin.de/en/Products/Linear-guideways/Linear-guideway-accessories/Lubrication-fittings/Push-in-fittings/Push-in-fitting-straight-4-M5x0%2C8/p/20-000439) |
| HIWIN 20-000465 push-in fitting, 90° | M5×0.8 → Ø4 mm | linear guide lubrication | [hiwin.de](https://www.hiwin.de/en/Products/Linear-guideways/Linear-guideway-accessories/Lubrication-fittings/Push-in-fittings/Push-in-fitting-angled-4-M5x0,8/p/20-000465) |
| SMC IN-289 one-touch fitting | M6 or R1/8 → Ø4 mm | grease on linear guides, 2.5 MPa | [SMC sheet](https://smccatalog.partbuilder.smcpneumatics.com/assets/pg/en-jp/files/sp003c-007e.pdf) (only if your port is M6) |
| THK A-M5×0.8 / B-M5×0.8 nipple | M5×0.8 | spare nipple | [en_a24_035.pdf](https://tech.thk.com/en/products/pdf/en_a24_035.pdf) |
| SKF fittings for lubrication systems | many | tube 2–10 mm, grease up to NLGI 2 | [SKF catalogue 2026](https://cdn.skfmediahub.skf.com/api/public/0901d1968005021c/pdf_preview_medium/0901d1968005021c_pdf_preview_medium.pdf) |

**Check** the pressure rating of the HIWIN fittings on their data page before you use a
high-pressure pump.

## 4. Which pump

Two set-ups fit a machine with a few blocks.

**A. A grease-nipple manifold (simplest).** A small plate on the machine frame holds one grease
nipple per block. A tube runs from each nipple to one block. You grease each nipple with the
THK MG70 grease gun. You choose and count the shots per block.
[THK MG70 grease gun](https://www.thk.com/eu/en/products/accessories_for_lubrication/lubrication_equipment/grease_gun_unit)
([photo](https://www.thk.com/eu/assets/images/products/lubrication_equipment_grease_gun_unit.png),
[sheet](https://tech.thk.com/en/products/pdf/en_a24_033.pdf)). It takes the 70 g THK cartridges.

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

**Recommendation.** Start with **A**. It uses THK's own grease and gun, costs little, and you
see each block's shots. Move to **B** when the machine has more blocks or when an operator, not
an engineer, does the greasing. Then size the distributor outlets so that each stroke gives the
amount THK names for the SSR15.

**Check** the outlet thread and tube size on the datasheet of the pump you choose: they differ
between makers.

## 5. How the pump connects to the block

```text
 Set-up A                                   Set-up B
 MG70 grease gun                            hand-lever pump
      │ (nozzle on nipple)                        │ outlet thread, see pump datasheet
 manifold plate: 1 nipple per block         progressive distributor (1 outlet per block)
      │ fitting → tube Ø4 mm                      │ fitting → tube Ø4 mm
      ▼                                           ▼
 push-in fitting M5×0.8 → Ø4 (straight or 90°), screwed into the block in place of PB1021B
```

- Unscrew the PB1021B nipple. Screw in the push-in fitting by hand, then snug. THK warns: do not
  overtighten a nipple or fitting ([en_a24_035.pdf](https://tech.thk.com/en/products/pdf/en_a24_035.pdf)).
- Use the tube that the fitting maker names (outer diameter 4 mm). Cut it square and push it in
  to the stop.
- Fill each tube with grease **before** you connect it to the block. Air in the tube means the
  first shots give no grease.
- The tube moves with the block. Route it in a cable chain or with a loop, so that it does not
  kink or rub.

## 6. How to know the block is full

**What THK says** (FAQ and LM Guide manual):

- Give one or two shots, then move the block over a stroke of about five times its own length.
  Repeat until grease covers the whole raceway
  ([THK LM Guide manual, page 20](https://www.manualslib.com/manual/2060219/Thk-Lm-Guide.html?page=20)).
- Grease about every 100 km of travel, or every three to six months
  ([THK FAQ 0041](https://www.thk.com/eu/en/products/faq/lm_guide/-/0041/modal.html)).

**What you can see.** A thin ring of fresh grease at the seal lips and on the rail after a few
strokes shows the block is greased. Grease that runs out of the seals in lumps means too much.
Through a tube you cannot see the block, so **count the amount**, not the look.

**What is missing.** THK gives no amount in grams or cm³ for the SSR15. **Ask THK** for the
first fill and the refill amount per block. Write the answer into this page.

## 7. An angled fitting straight into the block

**HIWIN 20-000465**, push-in fitting 90°, M5×0.8 to Ø4 mm tube
([hiwin.de](https://www.hiwin.de/en/Products/Linear-guideways/Linear-guideway-accessories/Lubrication-fittings/Push-in-fittings/Push-in-fitting-angled-4-M5x0,8/p/20-000465)).
It fits only if the port is M5×0.8 (see section 2). The 90° body must clear the rail and the
end seal: **check** in CAD before you order.

If the port turns out to be M4×0.7, I found no push-in fitting for M4 made for grease. Then ask
THK to fit an M6 port or a tube fitting at the factory.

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

## What to ask THK

1. Is the PB1021B port on the SSR15XV M5×0.8?
2. How many grams (or cm³) of AFB-LF for the first fill and for each refill of one SSR15XV block?
3. May a soft grease (NLGI 0 or 00) for line systems be added to a block filled with AFB-LF?
4. Can THK fit the port on the side (pilot hole Ø3) or fit a tube fitting at the factory?

THK Europe has no Belgian office. The Benelux office is in Eindhoven
([THK Europe locations](https://www.thk.com/eu/en/company/domestic_base/)).

## Sources

- THK LM Guide general catalogue 515-3E, pages A1-14, A1-114, A1-578, A1-633, A1-635:
  [`datasheets/thk-lm-guide-general-catalog-515-3E.pdf`](datasheets/thk-lm-guide-general-catalog-515-3E.pdf).
  The page images in [`datasheets/lubrication/`](datasheets/lubrication/) are cut from it.
- THK catalogue chapter A24 (lubrication), sheets `en_a24_005` to `en_a24_037` at
  `https://tech.thk.com/en/products/pdf/`, read on 2026-12-02.
- The other web pages are linked where they are used, read on 2026-12-02.
