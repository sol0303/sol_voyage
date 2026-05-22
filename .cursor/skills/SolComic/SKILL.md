---
name: sol-comic
description: >-
  Generates pencil-sketch comic panels and multi-panel layouts in the SolComic
  style (Dexmal-inspired palette, hand-drawn line art, enclosed panel borders).
  Use when the user mentions SolComic, SolComic.md, pencil comic, 四格漫画,
  storyboard sketch, drone delivery illustration, Dexmal-style sketches, or
  the character Mooves.
---

# SolComic

Hand-drawn pencil comic style for robotics / delivery narratives. Reference brand tone from [dexmal.com](https://www.dexmal.com/) without copying photo-real renders.

## Visual Language

| Element | Rule |
|--------|------|
| Line work | Thin graphite pencil strokes; slight wobble; optional faint parallel stroke. **Not** thick crayon, **not** clean CAD/vector |
| Shading | Cross-hatching only; no smooth gradients |
| Background | Warm beige-grey paper (米灰色); sample from source edges if compositing. Typical RGB ≈ `(232, 223, 215)` / `#E8E4DC`. Optional sparse light pixel dots |
| Accent | Mustard yellow `#B88E2F`–`#C19A2D` for drone top shell, locker trim, meal-box lower band |
| Neutrals | Black `#000000` / charcoal for arms, rotors, outlines; white for box tops and robot body |

## Characters

### Mooves

Recurring human cast member. **Name: Mooves** (always spell exactly `Mooves`).

| Trait | Spec |
|-------|------|
| Face | Large round dark eyes with small highlights; thin brows; small nose; gentle smile; soft pink cheek cross-hatch |
| Hair | Long straight black hair, shoulder-length or longer, simple pencil strand texture |
| Top | White collared shirt + **checkered vest only** (pencil cross-hatch grid, not flat digital) |
| Bottom | **Plain** light trousers — **no** checkerboard on pants |
| Feet | Simple light loafers |
| Palette | Black/charcoal pencil + minimal pink; no mustard yellow on Mooves |

**Reference assets** (match when redrawing; project path `assets/comic/`):
- Bust: `assets/comic/solcomic-girl-portrait.png`
- Full body: `assets/comic/solcomic-girl-fullbody.png`

Prompt snippet when Mooves appears:

```
Mooves, SolComic pencil character: long black hair, big eyes, pink cheek hatching,
white shirt, checkered vest, plain light pants (no checkered pants), loafers.
```

## Recurring Assets (keep consistent across panels)

**Delivery drone (quadcopter)**
- Yellow top body, black underside/arms/landing gear, small front camera
- Meal box under body or on winch: **white top ⅔, yellow bottom ⅓**, thin label rectangle on side

**Pickup locker**
- White pillar, wide flat canopy, yellow-framed 8-door grid (01–08), simple screen area above doors

**Robot (Dexmal-inspired)**
- **Black + white only** on robot (no yellow on robot)
- Astronaut bubble helmet, dark visor, two round eyes inside
- Optional: official **DEXMAL** wordmark on **forearm** (小臂): geometric X icon (four-stroke / chevron mark) + bold geometric sans-serif **DEXMAL** (barless **A**). Crop from site header if compositing

## Motion & Scene Cues

- Flying: propeller blur circles, diagonal speed lines, optional simple hatching clouds
- Winch drop: vertical cable from belly, claw, box below with short downward motion lines
- Pose: slight tilt forward/up for flight; avoid perfectly axis-aligned boxes

## Single-Panel Generation (`GenerateImage`)

Use explicit constraints in the prompt:

```
Hand-sketched pencil illustration, SolComic style.
Beige-grey paper background #E8E4DC with subtle pixel texture.
Rough overlapping pen lines, cross-hatch shadows, NOT vector, NOT photoreal.
[Subject]. Colors: mustard yellow #B88E2F accents, black, white only.
No readable brand text unless requested.
```

Pass prior panel paths as `reference_image_paths` when continuing a sequence.

## Four-Panel Layout

**Order (filename 1–4):**

| Position | Index |
|----------|-------|
| Top-left | 1 |
| Top-right | 2 |
| Bottom-left | 3 |
| Bottom-right | 4 |

**Layout rules**
- Each panel: **closed** thin pencil rectangle border only
- **No** center cross dividers between panels
- Gutter gap (~14px) filled with sampled paper color
- Outer margin (~56px) on full canvas to expose border edges
- Background color: average edge pixels from all panel images (do not hardcode if sources differ)

**Merge script** (run after panels exist):

```bash
cd assets/comic
python merge_comic.py panel1.png panel2.png panel3.png panel4.png
```

Or from repo root: `python .cursor/skills/SolComic/scripts/merge_comic.py` with four paths as argv. Output: `comic-4panel.png` in cwd.

## Panel Border Algorithm (Pillow)

1. `sample_paper_color()` from image edges  
2. Place 2×2 panels with gutter; paste on paper-colored canvas  
3. `draw_pencil_rect()` per cell: 1px main stroke `(68,66,62)` + 1px faint `(118,116,112)`, wobble ≤1px  
4. Expand canvas by `OUTER_MARGIN` with same paper color  

## Checklist Before Delivery

- [ ] Style is sketchy pencil, not wax-heavy or vector-flat  
- [ ] Background matches panel paper tone  
- [ ] Drone + meal box colors match series spec  
- [ ] Robot (if any) is monochrome; logo on forearm only if requested  
- [ ] Mooves: vest checkered, pants plain; name spelled **Mooves**  
- [ ] Multi-panel: per-panel borders yes, center cross no, outer margin yes  

## Anti-Patterns

- Thick multi-stroke “crayon” dividers  
- Pure white `#FFFFFF` background when series uses beige-grey  
- Yellow on robot body  
- Burger/food unless user asks; default cargo is gear for robot panel  
- Readable Meituan or other third-party logos unless explicitly requested  
