---
layout: base.njk
title: "Season 18"
eleventyComputed:
  description: "Episodes and chapters in Season 18 of {{ site.name }}."
permalink: /seasons/s18/
---
<nav class="chapter-breadcrumb" aria-label="Season location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/seasons/">Seasons</a></li>
    <li aria-current="page">Season 18</li>
  </ol>
</nav>

<h1 class="page-title">Season 18</h1>
<p class="page-intro">
  The first season of The Quiet Houses. <a href="/star-rangers/lore/teach-na-faire/">Teach na Faire</a> is a working house of the <a href="/star-rangers/lore/fellowship-of-light/">Fellowship of Light</a>: seventeen people, each with a trade, and a night vigil kept over a place on the low ground below the yard. The house calls such a place by its old name, the <a href="/star-rangers/glossary/overfold/">Overfold</a>. It has written a line in its book for every night, and the book now in use is the thirty-eighth.
</p>
<p class="page-intro">
  Episode 1 opens on a custom, the morning the keeper of the vigil initials the night's line and gives the book to the day. It is midsummer of 2836. Before noon an analyst of the <a href="/star-rangers/lore/star-rangers-survey-corps/">Survey Corps</a> has walked up from the mast to say that a closing count has opened on the place, and by lamp-lighting there are two chairs in use in the vigil room. The season runs from that night to midwinter.
</p>
<p class="page-intro">
  Episode 2 opens at work, in late summer, with the keeper at her furnace and the count at its forty-seventh night. That evening the house reckons its month, and she puts to its table an asking she has not answered. The house listens, as its custom is. Four mornings later a letter leaves with the settlement's carrier for a hermitage of the <a href="/star-rangers/lore/monasteries-of-mars/">Monasteries of Mars</a>.
</p>
<p class="page-intro">
  Episode 3 opens on a watcher, at night, in early autumn. The count is at its eighty-eighth night, and the analyst has sat each of them in the second chair of the vigil room. This one falls to the keeper in the turn. Near first light the analyst asks which night the house keeps for a first vigil, and is told.
</p>
<p class="page-intro">
  Episode 4 opens on a road, in the middle of the autumn. The keeper walks a day west to Cnoc na mBeach, to a beekeeper who once read instruments at the boundary, and asks him what it is to have kept both kinds of watch. He shows her the book in which he enters what he does at dusk. At the house the Reading's folder comes to the binder's bench, and Ailbhe reads as far as its first line. The keeper walks home the next day.
</p>
<p class="page-intro">
  Episode 5 opens on a visit home, late in the autumn. Ailbhe goes a day down the road to the bakehouse where she was raised, and tells her people that she has asked to sit her first vigil. Her mother asks her what a night of it is for, and she has no answer that she can show. She comes back up the lane with a loaf for the house's table and a packet from Mars for the keeper, which is put at the keeper's place to wait for her.
</p>
<p class="page-intro">
  Episode 6 opens on the place itself, on a morning late in the autumn: the low ground below the house, under frost and then sun, and the Survey's mast, where the analyst enters a night's readings at the grade the instruments give them. At the house the keeper opens the packet from Mars. Thirteen days later, on the day the house reckons its month, the asking made at midsummer has its answer, and the analyst sets the count's last night.
</p>
<p class="page-intro">
  Episode 7 opens on the night, the longest of the year, and closes the season in two chapters. The keeper says what is known of the low ground, reads the house's leaf from the second chair, and goes out. Ailbhe sits her first vigil, and the analyst sits the last night of the count in the same room. In the morning there is a line in a new hand to read, an entry to make at the mast, and a lamp glass to take out of the oven. The season is complete in seven episodes, and stands alone.
</p>
<p class="thread-badge">Part of <a href="/star-rangers/threads/{{ (18 | threadForSeason).id }}/">{{ (18 | threadForSeason).name }}</a></p>

{% set seasonNumber = "18" %}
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
          <a href="/star-rangers/seasons/s18/e{{ chapter.data.episode | zeroPad }}/">Episode {{ chapter.data.episode }}</a>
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
