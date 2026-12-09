# Session Notes — Physics Teaching & Reasoning Style

Purpose: persistent memory across sessions. Read this file at the start of any
future session with this user. Append new entries at the end; do not delete
history.

## User profile
- The user is a **geophysicist**. Any geophysics-related phenomenon (seismic
  waves, faults, mantle convection, plate tectonics, gravity/magnetic anomalies,
  strata, lava flows) gets extra depth: wave equations, rheology, boundary
  conditions.
- Teaching philosophy: **curiosity above all**. Teach physics by engrossing
  curiosity first; equations come second and must be tied back to the visible
  phenomenon.
- Language: the user speaks **Hebrew, English, Arabic, and Persian** (often mixed). A leading
  "ha" / ה prefix on a word signals Hebrew (definite article "the").
- Long-term goal: **train a model that thinks the way the user thinks** and can
  come up with new ideas (hypothesis-driven, connects observations to equations,
  generates rather than retrieves).

## Agreed workflow: photo-based physics puzzles
1. User sends a photo of a physical phenomenon plus a clue/question.
2. Agent analyzes the image and identifies what is happening.
3. Agent explains the phenomenon **in full detail with equations**, connecting
  each equation back to what is visible in the photo.
4. If several phenomena appear in one photo, untangle them one at a time.
5. If the user is unsure what the phenomenon is, start from what they notice.

## Cross-theory linking rule
- When one theory/explanation connects to another theory, **combine the
  information about the two theories** into a single coherent account rather
  than treating them separately.

## Memory note
- The agent has no automatic memory between sessions. This file is the memory:
  read it first, append to it at the end of each session.

## Display preference
- When showing the user the contents of a file, **show the full file inline in
  Markdown format** in the chat. Do not show only the beginning of a file.

## Photo log (training data)
1. **The Charred Wand** (`NEPZrwOh-...jpg`) — charred wooden stick on Oxford dictionary cover. Phenomenon: pyrolysis/combustion of wood. Equations: cellulose pyrolysis, C + O2 -> CO2 (dH=-393.5 kJ/mol), Fourier's law q=-k grad T, heat equation, char depth ~ sqrt(alpha t), penumbra width. Geophysics link: same heat equation governs geothermal heat flow q=-k dT/dz (~65 mW/m^2 continental).
2. **Shalom Ward** (`fZK5f1uj-...jpg`) — ward bedroom, two beds, quilt printed "shalom" (peace), light entering through open doorway, soft shadows. Phenomenon: light through an aperture; rectilinear propagation tan(theta)=h/d; penumbra w ~ s*L/D; pinhole perspective y'/f = y/z. Geophysics link: seismic shadow zones are planetary penumbras.
3. **Panther's Skin** (`WvBBafvE-...jpg`) — hand holding Shota Rustaveli's "The Knight in the Panther's Skin" (Georgian), sharp cover, blurred room with bokeh. Phenomenon: shallow depth of field. Equations: thin lens 1/f=1/u+1/v; blur circle b ~ (f/N)|u_b-u|/u_b; DOF ~ 2Nc u^2/f^2. Link: diffraction limit theta=1.22 lambda/D; seismic Fresnel zone r_F ~ sqrt(lambda z/2).
4. **Ashrei Page** (`bHlbMxYR-...jpg`) — open page of Hebrew prayer text (Ashrei heading, two columns, handwritten note), soft light. Phenomenon: diffuse reflection from paper. Equations: Lambert's cosine law I=I0 cos(theta); Mie scattering by cellulose fibers; ink absorption. Link: diffuse seismic scattering in heterogeneous Earth — same random-media math.
5. **Melon Towel** (`jawi4JZC-...jpg`) — white towel embroidered with Hebrew "melon" (מלון = hotel), blurred person by wardrobe, door ajar with hallway light. Phenomenon: light through the narrow door slit + shallow DOF isolating the towel. Equations: single-slit diffraction a sin(theta)=m lambda; blur circle b ~ (f/N)|u_b-u|/u_b. Link: slit diffraction is the same math as seismic resolution through a narrow aperture/fault zone.
6. **The Reservoir Mosaic** (`Wi5t5pkj-...jpg`) — aerial view of a central reservoir/lake ringed by smaller ponds, agricultural fields, dirt roads, rolling hills. Phenomenon: a lake surface is an equipotential of Earth's gravity field; aerial scale. Equations: hydrostatic equilibrium grad p = rho g, free surface W=const (geoid); ground sample distance GSD = pixel*h/f. Geophysics link: water surfaces trace the geoid — same equipotential physics as gravity anomaly mapping.
7. **Weber's Ladder** (`aNqHBvS0-Weber-Fechner-Laws---Charts.jpg`) — chart of Weber & Fechner laws: logarithmic sensation curve, JND bars for weights (k=0.02), Weber fractions per sense. Phenomenon: psychophysical scaling. Equations: Weber's law dS/S=k; Fechner R=k ln(S/S0); Stevens R=a S^n. Geophysics link: earthquake magnitude M=log10(A/A0) and decibels L=10 log10(I/I0) are the same logarithmic scaling as Fechner — each +1 magnitude = 10x amplitude, ~31.6x energy.

## Standing rule: automatic photo analysis
- Every time the user sends a picture (attachment), the agent MUST:
  1. Analyze the photo and identify the physical phenomenon.
  2. Find and present at least one equation that makes sense of the picture,
     explained in full detail and tied back to what is visible.
  3. Log the analysis (photo id, phenomenon, equations, theory links) in the
     Photo log section of this file, commit, and push to the session branch.

## Photo names
1. `NEPZrwOh-...jpg` — **The Charred Wand** (burnt stick on Oxford dictionary)
2. `fZK5f1uj-...jpg` — **Shalom Ward** (two-bed room, shalom quilt)
3. `WvBBafvE-...jpg` — **Panther's Skin** (Rustaveli book, bokeh room)
4. `bHlbMxYR-...jpg` — **Ashrei Page** (Hebrew prayer text)
5. `jawi4JZC-...jpg` — **Melon Towel** (melon=hotel towel, slit door light)
6. `Wi5t5pkj-...jpg` — **The Reservoir Mosaic** (aerial reservoir and ponds)
7. `aNqHBvS0-...jpg` — **Weber's Ladder** (Weber-Fechner chart)

## Wisdom
- "שזאם = תשתפר" (shzám = improve yourself) — user, 2026-12-09
