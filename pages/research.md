---
permalink: /research/
title: "Research"
header:
  overlay_image: /images/sunset_at_kitt_peak.webp
  credit: >-
    "[Sunset at Kitt Peak](https://noirlab.edu/public/images/iotw2237a/)," KPNO/NOIRLab/AURA/NSF/P. Marenfeld. Cropped. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
---

I'm an astrophysicist interested in galaxies, cosmology, and machine learning. I analyze large astronomical datasets to extract fundamental insights into our Universe, using data from the Dark Energy Spectroscopic Instrument (DESI), the Dark Energy Survey (DES), and other large astronomy surveys. Four broad questions drive my research.

* What are the properties of dark energy and dark matter, and does the standard model of cosmology predict them correctly?
* What is the relationship between galaxies and dark matter halos, the so-called galaxy-halo connection?
* What are the best methods to extract information from large astronomical datasets in an unbiased and maximally informative way?

To address these questions, most of my research projects touch on one, two, or all three of the following themes and methods. You can find a full list of my publications on [ORCID](https://orcid.org/0000-0002-2450-1366) and [SciX](https://scixplorer.org/public-libraries/NYc37mmySA2HdUg5pOzlrA).

# Galaxies and Dark Matter

{% include figure image_path="/images/desi_map.webp" alt="DESI galaxy map" caption='A zoomed-in portion of the galaxy map from the Dark Energy Spectroscopic Instrument (DESI). Each dot is a real galaxy and it's easy to visually recognize patterns in the distribution. My research focuses on analyzing the distribution of galaxies, down to the smallest scales visible in this image, to learn about galaxies, dark matter, and dark energy. Image credit: "[Zoomed-in portion of DESI’s year-five map](https://noirlab.edu/public/images/noirlab2610a/)," DESI Collaboration and DESI Member Institutions/DOE/KPNO/NOIRLab/NSF/AURA/R. Proctor, image processing: M. Zamani (NSF NOIRLab). [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)' %}

In the standard model of cosmology, dark matter halos, structures of dark matter, are the seeds around which gas condenses to form stars and galaxies. While the distribution of dark matter is an important ingredient in cosmology, the relationship between dark matter and galaxies, the galaxy-halo connection, is critical to our understanding of how galaxies form and evolve. My work concentrates on small, non-linear scales, where gravity has made the matter distribution highly complex and questions about cosmology and the galaxy-halo connection are closely connected. These scales are challenging to interpret: they must be modeled with simulations, and significant uncertainties remain regarding how galaxies form and evolve. At the same time, they are expected to give the strongest constraints on cosmological parameters.

### Key Papers
{:.no_toc}

* [Lange et al. (2022)](https://scixplorer.org/abs/2022MNRAS.509.1779L/abstract), *Five per cent measurements of the growth rate from simulation-based modelling of redshift-space clustering in BOSS LOWZ*: In this work, we constrain cosmology using non-linear galaxy redshift-space clustering. Our constraints are roughly twice as stringent as those of comparable conventional studies on larger, linear and quasi-linear scales.
* [Lange et al. (2023)](https://scixplorer.org/abs/2023MNRAS.520.5373L/abstract), *Constraints on S<sub>8</sub> from a full-scale and full-shape analysis of redshift-space clustering and galaxy-galaxy lensing in BOSS*: This paper provides stringent constraints on cosmic structure growth by modeling non-linear galaxy redshift-space clustering and galaxy-galaxy lensing together. Our work has important implications for the S<sub>8</sub>-tension, an apparent mismatch in the structure growth amplitude between the Cosmic Microwave Background (CMB) and low-redshift galaxy data.
* [Karp, Lange, and Wechsler (2023)](https://scixplorer.org/abs/2023ApJ...949L..13K/abstract), *Anisotropic Satellite Galaxy Quenching: A Unique Signature of Energetic Feedback by Supermassive Black Holes?*: In this work by my summer student Juliana, we show that the preferential distribution of red satellite galaxies around central galaxies is likely caused by satellite accretion times rather than supermassive black holes.

# Gravitational Lensing

{% include figure image_path="/images/rubin_lensing.webp" alt="Cartoon comparing galaxy images with and without gravitational lensing" caption="Cartoon of gravitational lensing. Light from distant galaxies is deflected by the gravitational field around massive foreground galaxies. This coherently distorts the apparent shapes of galaxies (right) compared to what we would see without lensing (left). Image credit: [Jessie Muir](https://www.jessiemuir.com/2025-08-10-weaklensing-rubin/), a fellow cosmologist. Check out her other awesome [cartoons](https://www.jessiemuir.com/cartoons/)." %}

Gravitational lensing, the deflection of light by gravity, distorts the apparent images of galaxies. Lensing by large-scale structure has become a major probe of galaxy formation and cosmology. Much of my work focuses on measuring and interpreting gravitational lensing, especially galaxy-galaxy lensing: the lensing of background galaxies by the dark matter surrounding foreground galaxies. I use data from leading lensing surveys such as the Dark Energy Survey (DES), the Kilo-Degree Survey (KiDS), the Hyper Suprime-Cam (HSC) survey, and in the near future, I will also use data from the Nancy Grace Roman Space Telescope and the Vera C. Rubin Observatory.

### Key Papers
{:.no_toc}

* [Lange et al. (2019a)](https://scixplorer.org/abs/2019MNRAS.488.5771L/abstract), *New perspectives on the BOSS small-scale lensing discrepancy for the Planck ΛCDM cosmology*: This paper addresses the so-called lensing-is-low problem, a mismatch between the predicted and measured galaxy-galaxy lensing amplitude. We propose that resolving this tension may require a combination of assembly bias, baryonic feedback, and, potentially, a shift towards lower values of S<sub>8</sub> than those preferred by the CMB.
* [Lange et al. (2026a)](https://scixplorer.org/abs/2026ApJ...998..263L/abstract), *A Unified Photometric Redshift Calibration for Weak Lensing Surveys Using the Dark Energy Spectroscopic Instrument*: Here, we present a new method to calibrate the redshifts of galaxies in lensing surveys using neural networks and importance sampling. We also present the first unified analysis of galaxy redshifts for leading lensing surveys, using new data from DESI.
* [Lange et al. (2026b)](https://scixplorer.org/abs/2026ApJ..1010..170L/abstract), *Cosmological Constraints from Full-scale Clustering and Galaxy-Galaxy Lensing with DESI DR1*: This work presents the first cosmological constraints from non-linear galaxy-galaxy lensing measured with DESI.

# Machine Learning and Astrostatistics

{% include figure image_path="/images/machine_learning.webp" alt="Simulated map of the universe with galaxies from a full simulation (orange) and from a machine-learning prediction (blue)" caption="Example application of machine learning. Simulating galaxy formation with all the relevant physics (orange) is computationally expensive. Instead, we can run a cheap simulation of gravity alone and use machine learning to predict where galaxies form (blue). This approach was used in Alex Doytcheva's paper, as described below." %}

Essentially all my work involves extremely large data sets, requiring advanced statistical methods. Similarly, machine learning became indispensable for astrophysics well before the advent of large language models. In my work, I continuously develop new methods, often involving machine learning, to solve hard statistical problems.

### Key Papers
{:.no_toc}

* [Lange et al. (2019b)](https://scixplorer.org/abs/2019MNRAS.490.1870L/abstract), *Cosmological Evidence Modelling: a new simulation-based approach to constrain cosmology on non-linear scales*: In this paper, we present a new method to constrain cosmology using the distribution of galaxies on non-linear scales. Many of my recent works employ this method.
* [Lange (2023)](https://scixplorer.org/abs/2023MNRAS.525.3181L/abstract), *NAUTILUS: boosting Bayesian importance nested sampling with deep learning*: Sampling Bayesian posterior distributions is a ubiquitous problem in astrophysics and cosmology. In this work, I introduce a new algorithm, based on nested sampling and importance sampling, that samples Bayesian posteriors with few model evaluations. The corresponding code, nautilus, has been used in more than 200 works to date.
* [Doytcheva, Ferou, and Lange (2024)](https://scixplorer.org/abs/2024ApJ...977..184D/abstract), *High-precision Galaxy Clustering Predictions from Small-volume Hydrodynamical Simulations via Control Variates*: Cosmological simulations that include all relevant astrophysical effects are extremely computationally demanding. Together with my undergraduate research students Alex and Filomela, we show that gravity-only simulations, machine learning, and a statistical technique called control variates can be used to make high-precision predictions for full-physics simulations.

# Other Research

I also have broad interests across astrophysics. For example, I previously published work on the high-energy emission of gamma-ray bursts, the detectability of anisotropies in the diffuse gamma-ray background induced by dark matter annihilation, and the rest-frame near-infrared emission of high-redshift galaxies.

{% include image-credit.html %}