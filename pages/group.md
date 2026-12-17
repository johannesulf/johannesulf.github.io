---
permalink: /group/
layout: single
author_profile: true
toc: True
toc_label: Contents
toc_sticky: true
title: "Group"
header:
  overlay_image: /images/abell_3128.webp
  caption: "\"[Abell 3128](https://science.nasa.gov/asset/roman/abell-3128/)\" by NASA, Caltech/IPAC, STScI"
---

<img src="{{ '/images/group.webp' | relative_url }}" alt="Group photo" class="group-photo">

# Overview

Over the course of my career, I have had the pleasure of collaborating with many bright and curious undergraduate students on research. Some highlights of their accomplishments are below.

* __Publications__: Students in my group have been lead authors on four publications and co-authors on a number of other peer-reviewed papers.
* __Presentations__: Many students have presented their work at national and international meetings, including conferences of the American Astronomical Society (AAS), meetings of the Dark Energy Spectroscopic Instrument (DESI) collaboration, and expert workshops.
* __Awards and fellowships__: Students have also received awards and fellowships for their work, such as the AU Summer Scholars and Artists Fellowship, first place at the DCSGC-Jewel Joyner Student Conference, and the AU Robyn Rafferty Mathias Student Research Conference Award.

I usually start by drafting a mentorship agreement with the student that lays out expectations for both of us. We also discuss what the student wants to get out of the project, so I can align it with their academic and professional goals. Next, we make sure the student has the background needed to contribute to the research. Students often work with [software]({{ '/code/' | relative_url }}) that I developed myself. During the main part of the project, we meet weekly to discuss progress. The list below shows what students in my group have worked on.

I'm always looking for new students interested in projects in astrophysics and cosmology. I work with students at all stages of their academic careers, regardless of prior knowledge in physics, astronomy, or programming. If you're an American University student interested in research, just send me an email or stop by my office.

# Current Students

{% for student in site.data.students.current %}{% include student.html student=student %}{% endfor %}

# Former Students

{% for student in site.data.students.former %}{% include student.html student=student %}{% endfor %}
