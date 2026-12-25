---
layout: base.njk
title: "Season 22"
eleventyComputed:
  description: "Episodes and chapters in Season 22 of {{ site.name }}."
permalink: /seasons/s22/
---
<nav class="chapter-breadcrumb" aria-label="Season location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li aria-current="page">Season 22</li>
  </ol>
</nav>

<h1 class="page-title">Season 22</h1>
<p class="page-intro">
  The first season of The Fifth Millennium, <em>A Half Abroad</em>. It is set in 4275 and 4276, more than fourteen centuries after the present of every other season here. A survey party keeps a camp on the cold plains of a dry world. Down a stair that was cut for other feet, at a terrace in the cloud, it keeps two rooms, and there it meets the carriers: the few of the people below who climb out of their own air and cross the plains between one sea and the next.
</p>
<p class="page-intro">
  Episode 1 opens on a watcher. A carrier home from a crossing rinses in the rain and watches a visitor climb the stair, stop, do nothing, and climb again. The carrier asks the party's keeper one question about that. Her answer is in her file, and she gives it.
</p>
<p class="page-intro">
  Episode 2 opens on a document. The Oversight Council's reply arrives by light, four years old, to a question the party sent nine years ago. The master of the vessel and the keeper read it differently, and the keeper enters it at its grade.
</p>
<p class="page-intro">
  Episode 3 opens on a place. A room has stood on the terrace for nine years, built for carriers who come down off the plains, and no carrier has ever gone in. One comes as far as its door, and the physician who built it asks how a thing is given to a stranger here.
</p>
<p class="page-intro">
  Episode 4 opens at work. The physician sits at her bench with the table by which the party climbs, the morning after its eldest came up by it and woke with a sore shoulder. She works out why, and cannot finish, and a carrier is told what happened in the carrier's own speech.
</p>
<p class="page-intro">
  Episode 5 opens on a custom. In the dry season a carrier comes up the stair with clay from home and presses a piece of it on the ledge, where the party can watch. The physician presses what she owes, loses it in the fire, and presses that as well. The party's eldest comes down the wall to be handed her part.
</p>
<p class="page-intro">
  Episode 6 opens on an object. Half of a piece of fired clay lies on the keeper's table in the camp, and through one night she reads the record that came with the vessel beside it, looking for anything else the party ought to stand in its row. In the morning the party's eldest says what she can of her own long life.
</p>
<p class="page-intro">
  Episode 7 opens on a stranger on the path, and closes the season in two chapters. Late in the dry season someone who is not a carrier comes up the stair, cold, to count the party's row of clay and ask where else its workings have failed. Then the rains come back, and the party's eldest and a carrier leave the ledge at the same midday, one up the wall and one down.
</p>
<p class="thread-badge">Part of <a href="/star-rangers/threads/{{ (22 | threadForSeason).id }}/">{{ (22 | threadForSeason).name }}</a></p>

{% set seasonNumber = "22" %}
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
          <a href="/star-rangers/seasons/s22/e{{ chapter.data.episode | zeroPad }}/">Episode {{ chapter.data.episode }}</a>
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
  {% set emptyKind = "season" %}{% include "season-empty.njk" %}
{% endif %}

{% include "season-nav.njk" %}
