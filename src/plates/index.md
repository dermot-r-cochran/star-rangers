---
layout: base.njk
title: "Plates"
permalink: /plates/
eleventyComputed:
  description: "Pictures from the record of {{ site.name }}, chosen for this edition, each linking to the page it belongs to."
---
{#- A selection per edition, from lib/plates.js; each plate's image and alt
    come from its own page's front matter. Plates whose page this build does
    not carry drop out here, and scripts/check-plates.js keeps that from
    happening on a real edition. -#}
{% set platesShown = edition.id | editionPlates(collections.lore, collections.characters, collections.codex) %}
<h1 class="page-title">Plates</h1>
<p class="page-intro">
  Pictures from the record, chosen for this edition, each under the name of whoever in the record took it. Each one opens the page it belongs to.
</p>
<ul class="plates" role="list">
{%- for plate in platesShown %}
  <li class="plates__item">
    <a class="plates__link" href="{{ plate.url }}">
      <img class="plates__image" src="{{ plate.src }}" alt="{{ plate.alt }}" loading="lazy" />
      <span class="plates__title">{{ plate.title }}</span>
    </a>
    {%- if plate.credit %}
    <p class="plates__credit">{{ plate.credit.text }}
      {%- if plate.credit.url %} <a href="{{ plate.credit.url }}">{{ plate.credit.name }}</a>
      {%- elif plate.credit.name %} {{ plate.credit.name }}{% endif %}</p>
    {%- endif %}
  </li>
{%- endfor %}
</ul>
