---
layout: base.njk
title: "Season 17"
eleventyComputed:
  description: "Episodes and chapters in Season 17 of {{ site.name }}."
permalink: /seasons/s17/
---
<nav class="chapter-breadcrumb" aria-label="Season location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li aria-current="page">Season 17</li>
  </ol>
</nav>

<h1 class="page-title">Season 17</h1>
<p class="page-intro">
  Orbital Five-O's third season, and one case. In the late winter of 2830, the second winter after the form went back up Eden's ring, the crew of <a href="/star-rangers/lore/orbital-habitats-compact/">Halcyon</a>'s bonded hall puts a maintenance crate on the instrument for no better reason than that the instrument is free. The crate is forty-three kilograms heavier than its manifest. Its leg began at <a href="/star-rangers/lore/antariksha/">Antariksha</a>'s dock, so Halcyon's bureau cannot finish it, and it comes up to the task force, which does what it has done since a drone was berthed twice. It goes to look at the thing the paper describes.
</p>
<p class="page-intro">
  Episode 1 opens the case on Halcyon's floor, with a certificate that is in order, a form with every stamp on it, and a mass that agrees with neither. Episode 2 opens on a custom, the handover of the bureau's evidence store, on the morning its book has a line for something that will not go on a shelf. Episode 3 opens on a watcher, the Field Observer over the freight lanes of Antariksha, where the task force's notice is on every wall with a room on it and no name. Episode 4 opens at work, in the referral room of Antariksha's bureau, where a detective rules her sheets in two columns and has never sent one up with the second empty. Episode 5 opens on a promise kept, in the fourth bay, where a detective reads out an answer from the commissioning gate and asks nothing. Episode 6 opens on a first looking, in the hub of Antariksha's foundry, where an examiner of that gate reads a new tender before it has ever run. Episode 7 opens on a sheet coming back down to a desk, and closes the case in two chapters, the second of them from a viewpoint the season has kept until its end. The season stands alone, though a reader of <a href="/star-rangers/seasons/s04/">Season 4</a> and <a href="/star-rangers/seasons/s10/">Season 10</a> will know the letter, the raven and the shape of a close.
</p>
<p class="thread-badge">Part of <a href="/star-rangers/threads/{{ (17 | threadForSeason).id }}/">{{ (17 | threadForSeason).name }}</a></p>

{% set seasonNumber = "17" %}
{% include "season-portraits.njk" %}
{% set hasSeasonChapters = false %}
{% set currentEpisode = "" %}
{% for chapter in collections.chapters %}
  {%- if (chapter.data.season ~ "") == seasonNumber -%}
    {%- if not hasSeasonChapters %}{% set hasSeasonChapters = true %}{% endif -%}
    {%- set episodeValue = chapter.data.episode ~ "" -%}
    {%- if episodeValue != currentEpisode -%}
      {%- if currentEpisode %}</ul></div>{% endif -%}
      {%- set currentEpisode = episodeValue -%}
      <div class="season-block">
        <h2 class="season-block__title">
          <a href="/star-rangers/seasons/s17/e{{ chapter.data.episode | zeroPad }}/">Episode {{ chapter.data.episode }}</a>
        </h2>
        <ul class="chapter-list" role="list">
    {%- endif -%}
          <li class="chapter-list__item">
            <a href="/star-rangers{{ chapter.url }}">
              <span class="chapter-list__code">{{ chapter.data.id | upper }}</span>
              <span class="chapter-list__title">{{ chapter.data.title }}</span>{%- set mins = chapter | readingMinutes -%}{% if mins %}<span class="chapter-list__time">about {{ mins }} min</span>{% endif %}
              {%- if chapter.data.location -%}
              <span class="chapter-list__loc">{{ chapter.data.location }}</span>
              {%- endif -%}
            </a>
          </li>
  {%- endif -%}
{% endfor %}
{% if hasSeasonChapters %}
  </ul></div>
{% else %}
  <p class="page-intro">This edition carries no chapters of this season.</p>
{% endif %}

{% include "season-nav.njk" %}
