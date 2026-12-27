---
layout: base.njk
title: "Season 19"
eleventyComputed:
  description: "Episodes and chapters in Season 19 of {{ site.name }}."
permalink: /seasons/s19/
---
<nav class="chapter-breadcrumb" aria-label="Season location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li aria-current="page">Season 19</li>
  </ol>
</nav>

<h1 class="page-title">Season 19</h1>
<p class="page-intro">
  The first season of The Far Edge. The <a href="/star-rangers/lore/knarr-line/">Knarr Line</a> flies a far-edge run, out past the last of the Belt's worked claims and back, and at the end of it is the body where <a href="/star-rangers/lore/the-tally/">the Tally</a> have been moored for three centuries. It is told from one hauler of the convoy, which its crew call <a href="/star-rangers/lore/gudrid/"><em>Gudrid</em></a>. The leg is long and nothing on it can be hurried.
</p>
<p class="page-intro">
  Episode 1 opens on a custom, the first night out of <a href="/star-rangers/lore/knarrheim/">Knarrheim</a>. It is the early spring of 2838. The senior pilot, <a href="/star-rangers/characters/tove-strand/">Tove Strand</a>, tells the long one at the table of the common berth, and her company corrects her. The hull has one passenger, <a href="/star-rangers/characters/calla-brede/">Calla Brede</a>, a Ranger of the <a href="/star-rangers/lore/star-rangers-survey-corps/">Survey Corps</a> who makes the Corps' pictures. She writes down what she is told, listens to half of the story, and asks where she may work after the meal.
</p>
<p class="page-intro">
  Episode 2 opens at work, forty days out, with the passenger's plan in its ninth version. The medic, who also keeps the galley, gives her an order: two hours in every day, of which nothing is to come. She keeps it, and then keeps a log of keeping it, and brings the log to the galley to be read.
</p>
<p class="page-intro">
  Episode 3 opens on a place, the standing-off distance, in the summer of 2839. The senior pilot brings the hull to rest by a figure that is not her own. One person comes across from the Tally's hull: <a href="/star-rangers/characters/tare/">Tare</a>, a reader of the ledgers. The passenger has the lock lit for a picture, and the reader asks what the light is for.
</p>
<p class="page-intro">
  Episode 4 opens on a watcher, in the first days of the leg home. The reader counts the hull from her chair: the air, the water, the stores, the hours. The stores will not close, and nobody aboard can give her the figure. She takes it to the senior pilot, who answers by eye.
</p>
<p class="page-intro">
  Episode 5 opens on a thing on a wall, on the fiftieth day of the leg home. The reader has put a leaf up in the common berth: who has told at the table after the evening meal, for how long, and who has not yet. The company reads it and thanks her. For three evenings nobody begins one, and on the third the senior pilot asks the reader what she would like to do.
</p>
<p class="page-intro">
  Episode 6 opens on the hull itself, at turnover, in the late winter of 2840. At the end of the evening meal on the two hundred and fortieth day of the leg home the drive goes down, the rotor is stopped and the hull is swung end for end. For the hour that takes, the company sits belted at the table and nobody speaks. When the weight is back and the berth has broken up, the senior pilot tells the reader what her question was, and what an estimate is. The reader answers with a count, and says what a count is for in her own hull. Then she asks the pilot for a figure.
</p>
<p class="page-intro">
  Episode 7 is the finale, in two chapters. The first opens on the night: the end of the evening meal on the four hundred and eightieth day of the leg home, in the autumn of 2840, when the drive goes down and the leg is over. The reader asks to be shown the leaf on which the passenger wrote the senior pilot's three figures on the first night out. She lays her own count of the leg beside it, a line at a time, and makes an entry. Then the engineer tells a story from its first sentence to its last. The second chapter is Knarrheim. The hull comes onto its collar a little before the middle of that night, with the passenger asleep at the table. In the forenoon of the next day the Survey's reader begins to turn every leaf that the Survey wrote at the three showings, and is done an hour and more into the afternoon. Later that afternoon the passenger files her return, and the senior pilot signs for the next leg.
</p>
<p class="thread-badge">Part of <a href="/star-rangers/threads/{{ (19 | threadForSeason).id }}/">{{ (19 | threadForSeason).name }}</a></p>

{% set seasonNumber = "19" %}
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
          <a href="/star-rangers/seasons/s19/e{{ chapter.data.episode | zeroPad }}/">Episode {{ chapter.data.episode }}</a>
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
