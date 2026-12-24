---
layout: base.njk
title: "Atlas"
eleventyComputed:
  description: "A hierarchical map of every documented galaxy, star system, and world in {{ site.name }} canon."
---
<img class="page-hero-image" src="/star-rangers/images/hero/atlas-chart.jpg" alt="A row of clear glass blocks running away along a pale stone table in cool window light, the nearest holding a star cluster, a spiral galaxy and scattered stars as white flecks that cast soft speckled shadows, with empty hollows in the table beside them" />
<h1 class="page-title">Atlas</h1>
<p class="page-intro">
  Not every place mentioned in the record has been surveyed closely enough to map. This atlas shows the galaxies, star systems, and worlds that have — grouped by where they actually sit, not by when they were written down.
</p>

{% macro atlasCard(entry, level) %}
<a class="codex-card" href="/star-rangers{{ entry.url }}">
{% if entry.data.image %}
<img class="codex-card__thumb" src="/star-rangers/images/{{ entry.data.image | loreImageRel }}" alt="{{ entry.data.image_alt | default(entry.data.title) }}" />
{% endif %}
<p class="codex-card__category">{{ entry.data.locationType | default("Location") }}</p>
<h{{ level }} class="codex-card__title">{{ entry.data.title }}</h{{ level }}>
</a>
{% endmacro %}

{% set locationEntries = collections.lore %}
{% set galaxies = [] %}
{% for entry in locationEntries %}
{% if entry.data.category == "Locations" and entry.data.galaxy %}
{% if entry.data.galaxy not in galaxies %}
{% set galaxies = galaxies.concat([entry.data.galaxy]) %}
{% endif %}
{% endif %}
{% endfor %}

{% if galaxies.length %}
{% for galaxy in galaxies %}
<section class="lore-category-section" aria-labelledby="atlas-galaxy-{{ galaxy | lower | replace(' ', '-') }}">
<h2 class="season-block__title" id="atlas-galaxy-{{ galaxy | lower | replace(' ', '-') }}">{{ galaxy }}</h2>

{% set systems = [] %}
{% for entry in locationEntries %}
{% if entry.data.category == "Locations" and entry.data.galaxy == galaxy and entry.data.system %}
{% if entry.data.system not in systems %}
{% set systems = systems.concat([entry.data.system]) %}
{% endif %}
{% endif %}
{% endfor %}

{% for system in systems %}
<div class="atlas-system">
<h3>{{ system }}</h3>
{% set inSystem = [] %}
{% for entry in locationEntries %}
{% if entry.data.category == "Locations" and entry.data.galaxy == galaxy and entry.data.system == system %}
{% set inSystem = inSystem.concat([entry]) %}
{% endif %}
{% endfor %}
{% set places = inSystem | nestPlaces %}
<div class="codex-grid">
{% for row in places %}
{{ atlasCard(row.place, 3) }}
{% endfor %}
</div>
{% for row in places %}
{% if row.inside.length %}
<h4 class="atlas-within">On and around {{ row.place.data.title }}</h4>
<div class="codex-grid">
{% for entry in row.inside %}
{{ atlasCard(entry, 5) }}
{% endfor %}
</div>
{% endif %}
{% endfor %}
{% if system == "Sol System" %}
<p class="page-intro">Also in this system, referenced but not yet individually documented: Earth, the Belt, and the Marsh Causeway.</p>
{% endif %}
</div>
{% endfor %}

{% set unplaced = [] %}
{% for entry in locationEntries %}
{% if entry.data.category == "Locations" and entry.data.galaxy == galaxy and not entry.data.system %}
{% set unplaced = unplaced.concat([entry]) %}
{% endif %}
{% endfor %}
{% if unplaced.length %}
<div class="atlas-system">
<h3>Stars not yet named in the record</h3>
<p class="page-intro">These worlds are known, but as of this edition, 2826 UCSD, the record holds no name for the star each one circles: a survey catalogue number at most, and sometimes not even that. A later edition may add one. Each world's own page says what is known of its star so far.</p>
<div class="codex-grid">
{% for entry in unplaced %}
<a class="codex-card" href="/star-rangers{{ entry.url }}">
{% if entry.data.image %}
<img class="codex-card__thumb" src="/star-rangers/images/{{ entry.data.image | loreImageRel }}" alt="{{ entry.data.image_alt | default(entry.data.title) }}" />
{% endif %}
<p class="codex-card__category">{{ entry.data.locationType | default("Location") }}</p>
<h3 class="codex-card__title">{{ entry.data.title }}</h3>
</a>
{% endfor %}
</div>
</div>
{% endif %}
</section>
{% endfor %}
{% else %}
<p class="page-intro">This edition doesn't carry the location entries the Atlas maps.</p>
{% endif %}

<p class="page-intro">
  Six worlds hold charter membership in the <a href="/star-rangers/lore/celtic-union-of-planets/">Celtic Union of Planets</a>; only five — Tír na nÓg, Ynys Wydrin, Aethelrock, Kernowek Reach and Drithane — have confirmed system placements so far. The sixth is known by name only.
</p>
