# Neuroimaging checks

Read only the part that affects the requested output. Report aggregate evidence and relative artifact pointers. Keep scan headers and participant identifiers private.

## Data and provenance

Map subject, visit, run, acquisition and derivative. Resolve duplicates and repeated scans before splitting. Check scanner, site, protocol, motion, exclusions and missing visits against the intended comparison. Verify the source, transforms, atlas version and ROI order. For BIDS data, inspect relevant sidecars and derivative metadata. If data are already versioned, retain the dataset revision and processing record.

## Analysis

Separate age at scan, elapsed time and between-person differences. Check repeated measures, dependence within families or sites, age coverage and any confounding of site with outcome. For held-out evaluation, trace fitted transforms, harmonization, feature selection and tuning to training data within each split. Record overlap, unavailable evidence and the population to which validation applies. Flag unresolved confounding before interpreting a biological mechanism.

## Display

Use the image affine and declared coordinate system to verify orientation. Resolve conflicting spatial metadata before interpreting anatomy. Distinguish display transforms from registration or resampling. State source and display spaces, interpolation and the left/right convention. Preserve source data.

For structural and diffusion MRI, place anterior at the top of axial slices and superior at the top of coronal and sagittal slices. Label A/P, S/I and L/R where applicable. Check final panels with coordinate fiducials or a synthetic ramp and visible landmarks, including the orbits when present. If cropped or stripped, disclose missing landmarks and verify from coordinates. Unresolved orientation fails figure QC.
