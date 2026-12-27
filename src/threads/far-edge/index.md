---
layout: base.njk
title: "The Far Edge"
description: "The Far Edge storyline thread — the Knarr Line's far-edge run, out past the last of the Belt's worked claims and back, told from a hauler's common berth."
permalink: /threads/far-edge/
---
<nav class="chapter-breadcrumb" aria-label="Thread location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/threads/">Threads</a></li>
    <li aria-current="page">The Far Edge</li>
  </ol>
</nav>

<h1 class="page-title">The Far Edge</h1>
<p class="page-intro">
  The <a href="/star-rangers/lore/knarr-line/">Knarr Line</a> has flown ice out of the Belt for five hundred years, and one of its headings is the far-edge run: out past the last of the worked claims and back, a leg long enough that the crew gives the hull a name before the registry does. At the end of it is the body where <a href="/star-rangers/lore/the-tally/">the Tally</a> have been moored for three centuries, and the run is the traffic that goes there. Nothing on it can be hurried, and nobody on it is short of anything. This thread is told from the hulls that fly it.
</p>
<p class="page-intro">
  Its first season opens in the early spring of 2838, aboard the hauler its crew call <a href="/star-rangers/lore/gudrid/"><em>Gudrid</em></a>, on the first night out of <a href="/star-rangers/lore/knarrheim/">Knarrheim</a>. The senior pilot tells the long one, as the first night's custom asks, and the hull's one passenger, a Ranger of the <a href="/star-rangers/lore/star-rangers-survey-corps/">Survey Corps</a>, asks where she may work after the meal. No case is opened and nobody is in the wrong. The thread stands alone, and a reader needs nothing from any other.
</p>

{% set threadId = "far-edge" %}
{% set allChapters = collections.chapters %}
{% set multiSeason = (allChapters | seasonsInThread(threadId) | length) > 1 %}
{% set hasThreadChapters = false %}
{% set currentSeason = -1 %}
{% for chapter in allChapters %}
  {%- if (chapter.data.season | threadForSeason).id == threadId -%}
    {%- if not hasThreadChapters %}{% set hasThreadChapters = true %}{% endif -%}
    {%- if chapter.data.season != currentSeason -%}
      {%- if currentSeason != -1 %}</ul></div>{% endif -%}
      {%- set currentSeason = chapter.data.season -%}
      <div class="season-block">
        {%- if multiSeason -%}
        <h2 class="season-block__title">
          <a href="/star-rangers/seasons/s{{ currentSeason | zeroPad }}/">{{ currentSeason | seasonLabel }}</a>
        </h2>
        {%- endif -%}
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
{% if hasThreadChapters %}
  </ul></div>
{% else %}
  {% include "thread-empty.njk" %}
{% endif %}
