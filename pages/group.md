---
permalink: /group/
layout: single
author_profile: true
title: "Group"
toc: True
toc_label: Content
toc_sticky: true
header:
  overlay_image: /images/abell_3128.webp
  caption: "\"[Abell 3128](https://science.nasa.gov/asset/roman/abell-3128/)\" by NASA, Caltech/IPAC, STScI"
---

<img src="{{ '/images/group.webp' | relative_url }}" alt="Group photo" class="group-photo">

# Overview

During my academic journey, I had the pleasure of collaborating with several bright and curious undergraduate students on research. Below, you can find some highlights of student accomplishments.

* __Publications__: Students in my group have contributed to four first-author publications, i.e., papers where the student was the lead author. Additionally, students have also been co-authors on a number of peer-reviewed publications.
* __Presentations__: Numerous students have given professional presentations at national and international conferences such as conferences of the American Astronomical Society (AAS), meetings of the Dark Energy Spectroscopic Instrument (DESI) collaboration, and expert workshops.
* __Awards and Fellowships__: Students also received awards and fellowships for their work such as the 
AU Summer Scholars and Artists Fellowship, first place at the DCSGC-Jewel Joyner Student Conference, and the AU Robyn Rafferty Mathias Student Research Conference Award.

My work with students typically starts by drafting a mentorship agreement that lays out expectations for the student and myself. Additionally, I discuss what the student wants to get out of the project and how I can best align it with their academic and professional goals. Next, we'll work together to make sure the student has the necessary background to successfully contribute to research. Fortunately, students will often work with [software]({{ '/code/' | relative_url }}) that I developed myself. Finally, during the main part of the research, I meet with students weekly to discuss progress. Check out the list below to see what students in my group have been working on.

I'm always looking for new students working on projects in astrophysics and cosmology. I work with all at all stages of their academic career regardless of prior knowledge in physics, astronomy, and programming. If you're a student at American University and interested in research, don't hesitate to reach out to me.

# Current Students

{% for student in site.data.students.current %}{% include student.html student=student %}{% endfor %}

# Former Students

{% for student in site.data.students.former %}{% include student.html student=student %}{% endfor %}
