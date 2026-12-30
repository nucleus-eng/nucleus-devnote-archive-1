---
title: "CSHL Synthetic Biology 2026 – Week 1 DevCells Module"
abstract: |
  Participants in the CSHL Synthetic Biology 2026 course's Week 1 DevCells module used the PURExpress cell-free expression system to express the deGFP and mScarlet reporter proteins, then assembled PURExpress reactions into liposome-encapsulated synthetic cells. PURExpress bulk reactions showed successful *in vitro* protein synthesis of both reporters, while synthetic cells exhibited increasing green fluorescence over a 6-hour incubation, confirming active transcription and translation within the liposome compartments. This module established the foundational cell-free expression and synthetic-cell assembly skills applied to more advanced DevCells modules later in the course.
---

# Introduction

The CSHL Synthetic Biology 2026 course brought together 16 participants with varied expertise and backgrounds from institutions across the world. Participants were divided into three groups—A, B, and C—to rotate through four research topics daily. One of these topics was Nanotechnology, which included sessions on DNA nanostructures, RNA circuits, and Developer Cells (DevCells). DevCells are non-living, genetically programmed biomolecular machines built from defined, purified parts. All designs, protocols, and software behind them are shared as open-source artifacts so labs can build on each other's work rather than starting from scratch. This DevNote presents the experiments conducted by the three groups over three different days during Week 1 to build a foundational understanding of DevCells using the PURE system and bottom-up synthetic cells. The skills and knowledge acquired during the first week were later used to develop more sophisticated experiments and modules in Week 2.

# Methods

<!-- REORDERED: moved from "# Bill of materials" to top of "# Methods" to match style guide -->
<!-- RENAMED: "Bill of materials" → "## Bill of Materials" to match style guide -->
## Bill of Materials

:::{table} Bill of Materials
:label: tbl-bom
:align: center

| Name | Product | Manufacturer | Storage Conditions |
| --- | --- | --- | --- |
| Energy Solution + *E. coli* tRNAs | Sol A | NEB (E6800) | -85 °C to -75 °C |
| PURE Protein Mix + *E. coli* Ribosomes | Sol B | NEB (E6800) | -85 °C to -75 °C |
| DNA template | pOpen-deGFP | b.next | -85 °C to -15 °C |
| RNAse Inhibitor, Murine | RNAse Inhibitor, Murine | NEB (M0314S) | -85 °C to -15 °C |
| Nuclease-free water | Nuclease-free water | ThermoFisher Scientific (AM9916) | 4 °C to 30 °C |
| PCR tubes | Thin-walled, RNase-free PCR tubes | ThermoFisher Scientific (AM12225) | Room temperature |
| Optical Adhesive Film | MicroAmp Optical Adhesive Film | ThermoFisher Scientific (4311971) | Room temperature |
| 384-well plate | 384 SV NoBind | Greiner Bio-One (784900) | Room temperature |
| Glucose | D-(+)-Glucose, 99.5% | Sigma-Aldrich (G8270-1KG) | Room temperature |
| Lipid-in-Oil Kit | 16:0-18:1 PC (POPC) + Cholesterol + Cy5.5 | b.next | 4 °C |
| 384-well glass bottom plates | 384-well glass bottom plates | Cellvis (P384-1.5H-N) | Room temperature |
| Optiprep | Optiprep | Serumwerk bernburg (1893) | Room temperature |
| Osmometer | Freezing-point osmometer | Advanced Micro-Osmometer Model 3300 | Room temperature |
:::

<!-- RENAMED: "# Protocol" → "## Protocol" to match style guide -->
## Protocol

### PURE Reaction Protocol

1. All components listed in the table below were removed from the -80 °C freezer and were thawed on ice.
2. The GFP or mScarlet fluorescence measurement protocol was loaded in the plate reader and it was preheated to 37 °C to measure protein expression kinetics.
3. The reaction setup was planned using the template below. A 35 µL reaction mastermix was prepared in a PCR tube on ice or a cold block.

   **Note:** The reaction was prepared on ice or a cold block to prevent protein expression from starting during assembly. This ensured the plate reader captured the complete fluorescence kinetics for deGFP expression.

:::{table} Template for PURExpress Reaction composition
:label: tbl-pure-reaction-template
:align: center

| Component | Stock Concentration | Unit | Final concentration | Unit | Volume for sample mastermix [µL] | Volume for negative control mastermix [µL] |
| --- | --- | --- | --- | --- | --- | --- |
| Sol A | 2.5 | × | 1 | × | 14 | 14 |
| Sol B | 3.33 | x | 1 | x | 10.51 | 10.51 |
| RNAse Inhibitor | 40000 | U/mL | 2000 | U/mL | 1.75 | 1.75 |
| pOpen-deGFP DNA template | 60 | nM | 3 | nM | 1.75 | 0 |
| Nuclease-free water | — | — | — | — | 6.99 | 8.74 |
| Total mastermix volume [µL] | | | | | **35** | **35** |
:::

4. The mastermix was mixed thoroughly by pipetting up and down 10–15 times until it appeared homogeneous and clear.
5. 10 µL of the mastermix was aliquoted in triplicate into a 384-well plate for fluorescence measurement. The reactions were spaced with at least one empty well between them, and the mastermix was dispensed at the bottom of each well.

   **Note:** The P20 pipette was set to 10.1 µL for the mastermix to be drawn, then it was dispensed into the plate well by the plunger being pushed to the first stop only—This prevented bubble generation.

6. Once all reactions were dispensed and the plate was ready for fluorescence measurement, it was sealed with an optical film to prevent evaporation.
7. deGFP or mScarlet fluorescence was measured in the plate reader while incubation at 37 °C was maintained.
8. Reagents were returned to their appropriate storage locations.

### Synthetic Cell Protocol

The following protocol was used to prepare liposomes containing a PURExpress reaction that expresses deGFP using the pOpen-deGFP DNA template. Successfully assembled liposomes started dark and increased in green fluorescence over time as deGFP was produced. A simple sugar (glucose) solution was used for the outer solution to maintain osmolarity, as described in the sections below.

The protocol involved four key stages:

:::{table} Synthetic Cell Preparation Outline
:label: tbl-syncell-outline
:align: center

| Stage | Process | Hands-on Time (hours) | Total Time (hours) | Notes |
| --- | --- | --- | --- | --- |
| 1 | Prepare stock buffers and lipids | 1 | 4 | To save time, liposomes were prepared using pre-made lipid-in-oil kits from b.next. |
| 2 | Assemble PURE Reactions | 0.5 | 0.5 | — |
| 3 | Encapsulate reactions inside Liposomes | 0.5 | 0.5 | — |
| 4 | Measure and Image | 0.5 | 1-4 | Observe deGFP expression for 6 hours at room temperature. |
:::

<!-- REVIEW: source headings for Steps 1-4 below contained stray literal Markdown heading-marker characters typed directly into the Word heading text (e.g. a Heading-3-styled paragraph reading "### Step 1: ..."). Treated as a docx-authoring/pandoc-conversion artifact and removed; heading depth normalized to this document's structure. -->

#### Step 1: Prepare Stock Buffers and Lipids

Pre-made lipids-in-oil kits from b.next were used; their composition is detailed below in the table below.

:::{table} Lipids-in-Oil Kit Composition
:label: tbl-lipid-kit
:align: center

| Component | Target Percentage (%) | Molecular Weight (g/mol) | Stock concentration (mg/mL) | Volume to add (µL) |
| --- | --- | --- | --- | --- |
| POPC | 70 | 760.076 | 25 | 162.17 |
| Cholesterol | 29.95 | 386.654 | 50 | 17.65 |
| Cy5.5 | 0.05 | 1366.32 | 1 | 4 |
:::

<!-- Formatted as a MyST note dropdown per source annotation: "(@CLAUDE: make this a Note dropdown in MyST)" -->
:::{note} Lipid Composition
:class: dropdown

The lipid-in-oil kit contains three components, each serving a distinct structural role. **POPC** (~70 mol%) is the primary bilayer-forming phospholipid; its asymmetric tail — one saturated chain, one unsaturated with a kink at the double bond — prevents tight packing and keeps the membrane fluid at room temperature. **Cholesterol** (~30 mol%) inserts between phospholipid tails, reducing permeability to small water-soluble molecules and increasing mechanical stability without rigidifying the bilayer. **Cy5.5** (EX = 680 nm, EM = 710 nm) (~0.05 mol%), a fluorescently labeled lipid, incorporates directly into the bilayer and is imaged on the 638 nm channel, letting you distinguish intact vesicles from oil droplets or debris and confirm that a GFP signal (488 nm channel) sits inside a compartment rather than free in solution.
:::

Prepare sugar stock solution

:::{table} Composition of glucose stock solution
:label: tbl-glucose-stock
:align: center

| Buffer | Target Concentration (M) | MW (kDa) | Weight (g) | Final Volume (mL) |
| --- | --- | --- | --- | --- |
| 2M Glucose Stock | 2.0 | 180.16 | 3.6 | 10.0 |
:::

1. 2M glucose stock solution preparation:
   1. 3.60 g glucose and 8.0 mL ddH₂O were combined in a 50 mL tube.
   2. Mixed vigorously until it was completely dissolved.
   3. Additional ddH₂O was added to achieve a final volume of 10 mL.

Outer Solution Preparation

1. 870 mM glucose outer solution was prepared using the 2M glucose stock solution.
2. The osmolarity was measured using an osmometer and, if necessary, the solution was diluted with water to achieve a final osmolarity of ~870 mmol/kg.

<!-- Formatted as a MyST note dropdown per source annotation: "(@CLAUDE: make this a Note dropdown in MyST)" -->
:::{note} Why Osmolarity Matters
:class: dropdown

Osmolarity, the concentration of solutes inside and outside the vesicle, is essential to successfully forming and maintaining liposomes. The balance of solute concentrations across the lipid bilayer directly influences water movement through osmosis. If the outer solution is hypotonic relative to the inner solution, water moves into the vesicle, causing it to swell and potentially burst. If the outer solution is hypertonic, water moves out, causing the vesicle to shrink or collapse. The inner solution should be 100–150 mmol/kg higher in osmolarity than the outer solution, so vesicles stay slightly turgid, but not turgid enough to burst. If the PURE reaction includes additional solutes, the outer solution's osmolarity may need to be increased accordingly: 50 mM NaCl, for example, dissociates into two ions and so raises osmolarity by 100 mmol/kg.
:::

#### Step 2: Assemble PURExpress Reactions (Inner solution)

1. All components listed in the table below were removed from their appropriate cold storage and were thawed on ice.
2. The reaction setup was planned using the template below. A 30 µL reaction was prepared in a 1.5 mL tube on ice or a cold block.

:::{table} Setting up a PURE reaction using NEB PURExpress
:label: tbl-pure-reaction-inner
:align: center

| Component | Stock Concentration | Unit | Final concentration | Unit | Volume for sample mastermix [µL] | Volume for negative control mastermix [µL] |
| --- | --- | --- | --- | --- | --- | --- |
| Sol A | 2.5 | × | 1 | × | 12 | 12 |
| Sol B | 3.33 | x | 1 | x | 9 | 9 |
| RNAse Inhibitor | 40000 | U/mL | 2000 | U/mL | 1.5 | 1.5 |
| pOpen-deGFP DNA template | 60 | nM | 3 | nM | 1.5 | 0 |
| Optiprep | 1.32 | mg/µL | 0.043 | mg/µL | 1 | 1 |
| Nuclease-free water | — | — | — | — | 5 | 6.5 |
| Total mastermix volume [µL] | | | | | **30** | **30** |
:::

3. Mix the reaction thoroughly by pipetting up and down 10–15 times until it appears homogeneous and clear.
4. Hold assembled reactions on ice until ready for encapsulation.

#### Step 3: Encapsulate PURE Reactions into Liposomes

:::{figure} figures/media/image4.png
:label: fig-emulsion-schematic
:align: center
:width: 75%

Schematic representation of emulsion phase transfer method for assembling synthetic cells. Image from *Liposomes 101* available at: [https://docs.nucleus.engineering/guides/liposome-workshop/main/](https://docs.nucleus.engineering/guides/liposome-workshop/main/).
:::

<!-- Formatted as a MyST note dropdown per source annotation: "(@CLAUDE: make this a Note dropdown in MyST)" -->
:::{note} How Encapsulation Works
:class: dropdown

Emulsifying the lipid-in-oil mixture with the PURE reaction shears the aqueous reaction into droplets suspended in oil, each coated with a single lipid monolayer (headgroups facing the aqueous phase, tails facing the oil). OptiPrep increases the density of these droplets so that, during centrifugation, they sediment through the oil layer into the outer solution below. As each droplet crosses that interface, it picks up a second monolayer already assembled there — closing the bilayer. Without OptiPrep, the droplets would not settle through the oil efficiently, and few vesicles would form.
:::

1. A 1.5 mL tube rack was set up with two 1.5 mL microcentrifuge tubes for each liposome encapsulation. The tubes were numbered according to the number of reactions assembled in Step 2. The two tubes for each reaction were labeled:
   1. **T**—transfer
   2. **L**—liposomes
2. 300 µL of 870 mmol/kg glucose outer solution was added to each of the tubes labelled **T**.
3. 150 µL of the lipids-in-oil mixture was added on top of each PURE reaction assembled in Step 2.
4. The lipids-in-oil and PURE reaction were emulsified by running the tube along a row of empty slots on the 1.5 mL tube rack 20–30 times, until a stable emulsion with an even milky color was formed.
5. Each emulsion was immediately layered over the transfer solution. The entire emulsion was slowly pipetted down the side of the corresponding **T** tube.
6. **T** tubes were centrifuged at 9000 g for 10 min at room temperature to pellet the liposomes. The hinges of each **T** tube were oriented outward in the centrifuge rotor to mark the pellet's location.
7. The liposomes were extracted from each **T** tube:
   1. The oil layer and lipid debris were removed from the top of each **T** tube by gently pipetting with a P1000 pipette first and then using P200 to remove the residual oil.
   2. Liposomes were gently extracted by pipetting 50 µL of pellet and outer solution from beside the pellet location.
   3. The 50 µL liposome sample was added to the respective liposome tube, **L**.
8. Liposomes were held on ice until the measurement was ready to be started.
9. The liposomes were pipetted into a well on a 384-well glass bottom plate.
10. Reagents were returned to their appropriate storage locations.

#### Step 4: Image Liposomes

1. The microscope and camera were turned on, and the imaging software "Squid" was launched. Imaging conditions were set up for brightfield, GFP fluorescence (488 nm excitation), and Cy5.5 fluorescence (638 nm excitation).
2. The plate was placed on the microscope, and focus was found by adjusting to the edge of a single well in brightfield. A well containing a sample of interest was located.
3. The system was switched to Cy5.5/red fluorescence imaging. Focus was found on liposomes just above the coverslip by backing the focus out until an entire field of liposomes appeared to lose focus simultaneously, then slowly moving back in until the liposomes were in sharp focus.
4. Images of liposomes were captured using a time-series, with images taken every 10 minutes for 6 hours.

<!-- RENAMED: "# Results and Observations" → "# Results" to match style guide -->
# Results

## PURExpress Bulk Reactions

Group B and Group C assembled the PURExpress reactions expressing deGFP and mScarlet proteins, respectively, from their corresponding DNA templates. T7-mScarlet linear DNA template was used to express mScarlet protein and pOpen-deGFP plasmid was used to express deGFP. In addition, a negative control reaction without the DNA template was included as a negative control for both experiments.

The composition of the reactions for both mScarlet and deGFP expression experiments are given in the tables below. A 35 μL mastermix was prepared for each reaction by each participant, and 10 μL aliquots were dispensed in triplicate into a 384-well plate for fluorescence measurements.

:::::{tab-set}

::::{tab-item} Group C — mScarlet
:sync: bom-groupc
:::{table} Group C PURExpress Reaction compositions expressing mScarlet protein
:label: tbl-groupc-mscarlet
:align: center

| Component | Input concentration | Unit | Final concentration | Unit | Volume for one reaction [µL] | Volume for negative control reaction [µL] |
| --- | --- | --- | --- | --- | --- | --- |
| Sol A | 2.50 | × | 1 | × | 14.00 | 14.00 |
| Sol B | 3.33 | x | 1.00 | x | 10.51 | 10.51 |
| T7-mScarlet | 100 | nM | 3 | nM | 1.05 | 0 |
| RNAse Inhibitor | 40000 | U/ml | 2000 | U/ml | 1.75 | 1.75 |
| Water | — | — | — | — | 7.69 | 8.74 |
| Total | | | | | **35** | **35** |
:::
::::

::::{tab-item} Group B — deGFP
:sync: bom-groupb
:::{table} Group B PURExpress Reaction compositions expressing deGFP protein
:label: tbl-groupb-degfp
:align: center

| Component | Input concentration | Unit | Final concentration | Unit | Volume for one reaction [µL] | Volume for negative control reaction [µL] |
| --- | --- | --- | --- | --- | --- | --- |
| Sol A | 2.50 | × | 1 | × | 14.00 | 14.00 |
| Sol B | 3.33 | x | 1.00 | x | 10.51 | 10.51 |
| pOpen-deGFP DNA | 60 | nM | 3 | nM | 1.75 | 0 |
| RNAse Inhibitor | 40000 | U/ml | 2000 | U/ml | 1.75 | 1.75 |
| Water | — | — | — | — | 6.99 | 8.74 |
| Total | | | | | **35** | **35** |
:::
::::

:::::

:::{figure} figures/media/image1.png
:label: fig2-groupc-mscarlet
:align: center
:width: 75%

PURExpress reactions from Group C expressing mScarlet protein from a linear DNA template. The reaction plate was incubated at 37 °C in a plate reader, with fluorescence measurements (Excitation: 569 nm, Emission: 594 nm, Gain: 50) recorded every 5 minutes over a 6-hour period.
:::

:::::{tab-set}

::::{tab-item} Raw fluorescence
:::{figure} figures/media/image5.png
:label: fig3a-groupb-degfp
:align: center
:width: 75%

PURExpress reactions from Group B expressing deGFP protein from a plasmid DNA template. The reaction plate was incubated at 37 °C in a plate reader, with fluorescence measurements (Excitation: 485 nm, Emission: 528 nm, Gain: 75) recorded every 5 minutes over a 6-hour period. 10 μL of 1 μM fluorescein was included in triplicate as a fluorescence standard.
:::
::::

::::{tab-item} Normalized to fluorescein
:::{figure} figures/media/image2.png
:label: fig3b-groupb-normalized
:align: center
:width: 75%

Fluorescence normalized to 1 μM Fluorescein for PURExpress reactions from Group B expressing deGFP protein from a plasmid DNA template.
:::
::::

:::::

Participants in Groups B and C successfully performed *in vitro* protein synthesis using the PURExpress system. The resulting raw time-series data from the plate reader was analyzed using the Nucleus Cell Developer Kit (CDK). Variances in final protein yield were observed among participants, likely due to differences in pipetting technique.

## Synthetic Cells

PURExpress reactions were encapsulated inside liposomes to prepare synthetic cells expressing deGFP. Synthetic cells were prepared by Group A and Group B using the protocol described in the methods section of this DevNote.

Preparations that successfully formed liposomes were observed using the Cephla Squid+ microscope at room temperature, with time-series measurements captured to track deGFP expression. Representative images from the beginning of the experiment and following a 6-hour incubation are provided in Figures 5-10. The imaging setup utilized the 488 nm channel for deGFP and the 638 nm channel for Cy5.5 detection. While minimal deGFP signal was found within the synthetic cells at the initial time point (t = 0), a significant proportion of the population showed bright green fluorescence by the final time point (t = 6 hours). This confirms that protein synthesis occurred from the DNA template via active transcription and translation within the liposome compartments.

<!-- Figures 4A/4B/4C rendered as tab-set pairs (t=0 hours / t=6 hours) per reviewer decision; :sync: keys coordinate all three tab-sets to switch together. Source presented each pair as one composite figure (two side-by-side images sharing one caption). -->

:::::{tab-set}

::::{tab-item} t=0 hours
:sync: t0-hours
:::{figure} figures/media/image7.png
:label: fig4a-t0
:align: center
:width: 75%

Synthetic cells, t = 0 hours. Integrated fluorescence channels for green (488 nm) and red (638 nm) wavelengths. The initial measurement (t = 0) was recorded 30 minutes following inner solution assembly, accounting for the duration of the liposome encapsulation process.
:::
::::

::::{tab-item} t=6 hours
:sync: t6-hours
:::{figure} figures/media/image11.png
:label: fig4a-t6
:align: center
:width: 75%

Synthetic cells, t = 6 hours. Integrated fluorescence channels for green (488 nm) and red (638 nm) wavelengths. The initial measurement (t = 0) was recorded 30 minutes following inner solution assembly, accounting for the duration of the liposome encapsulation process.
:::
::::

:::::

:::::{tab-set}

::::{tab-item} t=0 hours
:sync: t0-hours
:::{figure} figures/media/image6.png
:label: fig4b-t0
:align: center
:width: 75%

Synthetic cells, t = 0 hours. Integrated fluorescence channels for green (488 nm) and red (638 nm) wavelengths. The initial measurement (t = 0) was recorded 30 minutes following inner solution assembly, accounting for the duration of the liposome encapsulation process.
:::
::::

::::{tab-item} t=6 hours
:sync: t6-hours
:::{figure} figures/media/image10.png
:label: fig4b-t6
:align: center
:width: 75%

Synthetic cells, t = 6 hours. Integrated fluorescence channels for green (488 nm) and red (638 nm) wavelengths. The initial measurement (t = 0) was recorded 30 minutes following inner solution assembly, accounting for the duration of the liposome encapsulation process.
:::
::::

:::::

:::::{tab-set}

::::{tab-item} t=0 hours
:sync: t0-hours
:::{figure} figures/media/image8.png
:label: fig4c-t0
:align: center
:width: 75%

Synthetic cells, t = 0 hours. Integrated fluorescence channels for green (488 nm) and red (638 nm) wavelengths. The initial measurement (t = 0) was recorded 30 minutes following inner solution assembly, accounting for the duration of the liposome encapsulation process.
:::
::::

::::{tab-item} t=6 hours
:sync: t6-hours
:::{figure} figures/media/image9.png
:label: fig4c-t6
:align: center
:width: 75%

Synthetic cells, t = 6 hours. Integrated fluorescence channels for green (488 nm) and red (638 nm) wavelengths. The initial measurement (t = 0) was recorded 30 minutes following inner solution assembly, accounting for the duration of the liposome encapsulation process.
:::
::::

:::::

:::{figure} figures/media/image3.png
:label: fig5-groupb-raw-fluorescence
:align: center
:width: 75%

The raw fluorescence data from Group B's synthetic cells, containing the pOpen-deGFP plasmid, was processed to evaluate expression kinetics. For the majority of samples, the mean fluorescence intensity exhibited a temporal increase, although wells H8 and H9 proved to be notable exceptions. Significant variations in the total population count across different wells were observed, reflecting the inherent stochasticity of individual liposome preparations performed by different participants.
:::

<!-- RENAMED: "# Conclusion" → "# Conclusions and next steps" to match style guide -->
# Conclusions and next steps

The DevCells module of the CSHL Synthetic Biology 2026 course provided participants with a hands-on workshop in bottom-up synthetic cell preparation. The technical proficiency and protocols acquired during Week 1 were subsequently applied to the development and characterization of sophisticated experimental modules in Week 2, such as the tetR-aTc sensing module, Cx43 membrane translation module, and DNA nanopore membrane integration module.

## Participants

Corynne Stepjanie A. Adanho (UC Berkeley), Georgina Canto-Encalada (San Diego State University), Samuel Chen (University of Michigan), Hyungrok Choi (KRIBB), Sonja Danon (University of Michigan), Manuela Frias Gomez (Purdue University), Gabriela Garza (University of Michigan), Leopold Green (Purdue University), Sushmita Halder (Carnegie Mellon University), Dwon Jordana (University of Pittsburgh), Ravi Kalathur (St Jude Children's Res Hospital), Lukas Kneuer (TU Hamburg), Katherine Larina (Cornell University), Luis Montalvo-Gonzalez (Purdue University), Sergio Rengifo-Lozano (National University of Trujillo), Samuel Schaffter (NIST), Maobing Tu (University of Cincinnati), and Surendra Yadav (b.next).

<!-- REVIEW: pOpen-T7-deGFP.gb plasmid sequence file added at plasmids/pOpen-T7-deGFP.gb (from source Google Drive) and listed as a downloadable attachment in curvenote.yml. Consider also adding a :::{seqviz} directive per style guide (see other DevNotes using pOpen-deGFP) — not added here since that would be authoring new structure beyond verbatim ingest. -->

<!-- REVIEW: supplementary files from the Group A/B/C Google Drive folders have been added under experiments/:
  - experiments/20260722-groupC-purexpress-mscarlet/ — 20260722-groupC-platereader-analysis.ipynb, platemap, Cell/PURE .xlsx summaries, data/pure-timecourse-mScarlet-20260722-mscarlet-pure.txt
  - experiments/20260723-groupB-purexpress-degfp-and-syncell/ — 20260723-groupB-platereader-analysis.ipynb, 20260723-groupB-microscopy-analysis.ipynb, platemap, Cell/PURE .xlsx summaries, data/GFP-kinetics20260723-pure-gfp-kinetics_.txt
  - experiments/20260724-groupA-syncell/ — 20260724-groupA-microscopy-analysis.ipynb only
  All four notebooks are listed in curvenote.yml's toc.

  Resolved: Group C's Cell.xlsx/PURE.xlsx filenames were dated 20260622 (one month off from the 20260722 folder/platemap/data date) — corrected to 20260722-Cell.xlsx / 20260722-PURE.xlsx to match.

  Resolved: the notebooks were originally named identically across groups (platereader-analysis.ipynb in both Group B and C; microscopy-analysis.ipynb in both Group A and B), making them hard to tell apart outside their parent folder. Renamed with a group/date prefix per the style guide's notebook-naming convention (date + descriptive slug) — see the four paths above. Note this does not address the separate "Duplicate identifier" warnings curvenote check reports for these same notebook pairs — those are Jupyter cell/output UUIDs embedded in the .ipynb JSON itself (likely from copying a shared template), unrelated to the filename, and still unresolved.

  Resolved (with a content edit, by explicit request): renaming the files and setting notebook metadata title did not change the displayed page titles on the built site — MyST always promotes a document's own first heading as its page title, overriding both the filename and any frontmatter/metadata title. The two platereader notebooks shared the literal heading "# 1. Setup and Data Retrieval" (same CDK template origin as the duplicate-identifier issue above); both microscopy notebooks shared "## Load data". Per explicit instruction, amended only the text of that one heading line in each of the four notebooks to append "— Group X, Jul NN" — no other cell or line was touched (verified programmatically before writing). This is a deviation from the normal verbatim-notebook-content rule; flagging it here for visibility since it touches collaborator-authored notebook text, even though the changed text is organizational boilerplate rather than a scientific claim.

  Still needs reviewer attention:
  1. No raw microscopy images/TIFFs were found in the Drive folder for the synthetic-cell time-series imaging described in Results (Figures 4A-4C, "images... captured using a time-series, with images taken every 10 minutes for 6 hours") — only the analysis notebooks were shared. The source figures for 4A-4C came from the Google Doc's embedded images, not from these notebooks. Raw image data may need to be sourced separately if required for full reproducibility.
-->
