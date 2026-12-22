---
layout: base.njk
title: "Season 21"
eleventyComputed:
  description: "Episodes and chapters in Season 21 of {{ site.name }}."
permalink: /seasons/s21/
---
<nav class="chapter-breadcrumb" aria-label="Season location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li aria-current="page">Season 21</li>
  </ol>
</nav>

<h1 class="page-title">Season 21</h1>
<p class="page-intro">
  The first season of The Dark Register, <em>The Measure</em>. A <a href="/star-rangers/lore/star-rangers-survey-corps/">Survey Corps</a> mapping pass followed a newly measured drift route to its far end and found a light world of tall stems. It named the world Lentane, for the stems, filed <em>sapience not excluded</em>, and asked for a contact party. This season is that party's time on the ground, in 2842: four people on open rock, an hour's walk from the stems, and a hull in orbit under its made mind. The route home is certified as of a date, and the certificate's day is fixed.
</p>
<p class="page-intro">
  Episode 1 opens on a file: the mapping pass's page for the world, read on the last morning aboard. The party goes down at first light. The survey lead gives three standing orders on the rock before anything is unloaded, and the navigator reads the certificate's day into the camp log, as she will every morning. In the afternoon one figure stands off the nearest stem and does not move. After dark a voice comes from the stems.
</p>
<p class="page-intro">
  Episode 2 opens on a sound: the voice of the ninth night, as the party's listener hears it. Two files of the same nine nights do not agree, and the hull's mind says why. With the silences put back, the stand is heard to count, and on the tenth night the navigator gives the count back on the camp's signal horn.
</p>
<p class="page-intro">
  Episode 3 opens on a place at work: the rock where the stand breaks, through the long lens. From it a line of set poles and cord is built out across the open ground toward the camp, and the survey lead files three readings of it and chooses none. Two voices now answer the camp's count, and the party gets on faster with one of them. When the line ends forty paces from the shelter, one of the people of the stand comes out along it and calls from the last pole.
</p>
<p class="page-intro">
  Episode 4 opens on a small accident: the navigator misjudges a step beside the line and puts a hand on a cord. One sound comes from up the line, with no silence in it, and everyone of the stand in sight takes hold. Nobody is hurt. For days afterwards two of the people of the stand keep level with the party wherever it goes. The linguist asks leave to have the sound played back once, low, to learn whether it is a word, and enters what came of it under his own name.
</p>
<p class="page-intro">
  Episode 5 opens on a count: the navigator's morning figures, of which the log wants one. She works the rate at which the forward post has gone out along the line, and finds that half the days were lost and that the losing was the party's own: nobody came on a day the javelin stood raised, and a call stopped whenever the camp's mast turned. She brings it to the survey lead as a table. The hull's mind asks leave to be seen before it moves anything, the linguist files two readings, and on the forty-first morning the tenth call is answered.
</p>
<p class="page-intro">
  Episode 6 opens on weather: a squall crosses the stand, and everyone of the stand in sight takes hold. From the voices afterwards the linguist files, at his lowest band, what two of them are called by the others, and one marking that is on the squall and on every call made toward the camp. The navigator reads a sentence into the log where she had given a table. The survey lead reads an order of the first day against the file on four mornings, enters where it came from, and withdraws it, and the desk builds the one sentence it can.
</p>
<p class="page-intro">
  Episode 7 opens on a sentence, and closes the season in two chapters. The party's listener, who has said nothing to anyone on this world, is asked to say the one thing the desk has built. The javelin is raised and left standing, the four go out to the forward post for the night, and the sentence is said from the post's mark as the light goes and again after dark. Then there are five days, in which the post and the camp are struck and nothing that was brought is left, and a sixtieth morning.
</p>
<p class="thread-badge">Part of <a href="/star-rangers/threads/{{ (21 | threadForSeason).id }}/">{{ (21 | threadForSeason).name }}</a></p>

{% set seasonNumber = "21" %}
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
          <a href="/star-rangers/seasons/s21/e{{ chapter.data.episode | zeroPad }}/">Episode {{ chapter.data.episode }}</a>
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
