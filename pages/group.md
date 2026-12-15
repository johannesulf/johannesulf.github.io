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
  caption: "\"[Abell 3128](hhttps://science.nasa.gov/asset/roman/abell-3128/)\" by NASA, Caltech/IPAC, STScI"
---

<img src="{{ '/images/group.webp' | relative_url }}" alt="Group photo" class="group-photo">

During my academic journey, I had the pleasure of mentoring a number of bright and curious undergraduate students on research projects. I'm always looking for new students working on projects in cosmology, galaxy formation, and machine learning. If you're a student at American University and interested in research, don't hesitate to reach out to me.

## Current Students

{% for student in site.data.students.current %}{% include student.html student=student %}{% endfor %}

## Former Students

{% for student in site.data.students.former %}{% include student.html student=student %}{% endfor %}
