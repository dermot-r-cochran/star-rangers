---
layout: base.njk
title: "Venice"
description: "The Venice storyline thread — the floating city from inside its houses, with the people who keep them in repair, beginning with one door that drags on a kitchen floor."
permalink: /threads/venice/
---
<nav class="chapter-breadcrumb" aria-label="Thread location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/threads/">Threads</a></li>
    <li aria-current="page">Venice</li>
  </ol>
</nav>

<h1 class="page-title">Venice</h1>
<p class="page-intro">
  <a href="/star-rangers/lore/venice/">Venice</a> floats, and has done for centuries. Its old face was rebuilt exactly as it stood, leans and all, and people live behind it, in houses with stairs and shutters and doors. This thread stays in those houses, with the people who come to mend them.
</p>
<p class="page-intro">
  Its first season, <em>The Second Showing</em>, opens in the early autumn of 2826, in a kitchen on a second floor, with a door that drags. The matters are small ones. The thread stands alone, and a reader needs nothing from any other.
</p>

{% set threadId = "venice" %}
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
