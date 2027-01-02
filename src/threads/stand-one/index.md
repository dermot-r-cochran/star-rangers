---
layout: base.njk
title: "Stand One"
description: "The Stand One storyline thread: a wood of oak under a roof on Mars, and the people who keep it, beginning with the walk they take once in every Martian year."
permalink: /threads/stand-one/
---
<nav class="chapter-breadcrumb" aria-label="Thread location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/threads/">Threads</a></li>
    <li aria-current="page">Stand One</li>
  </ol>
</nav>

<h1 class="page-title">Stand One</h1>
<p class="page-intro">
  <a href="/star-rangers/lore/stand-one/">Stand One</a> is a wood of oak in a roofed rift on <a href="/star-rangers/lore/planets/mars/">Mars</a>, planted as the first of many and kept as the only one. This thread stays with the few people who answer for it: the ecologist who reads its trees, the keeper of its roof and water, and the board that walks it.
</p>
<p class="page-intro">
  Its first season, <em>There Were to Be Others</em>, opens in October 2826, when the first row of oaks comes into leaf. The thread stands alone, and a reader needs nothing from any other.
</p>

{% set threadId = "stand-one" %}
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
