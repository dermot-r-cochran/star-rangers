---
layout: base.njk
title: "The Quiet Houses"
description: "The Quiet Houses storyline thread — the working houses that keep a quiet: people with a trade and a watch, a custom kept every morning, and a question nobody can settle for them."
permalink: /threads/quiet-houses/
---
<nav class="chapter-breadcrumb" aria-label="Thread location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/threads/">Threads</a></li>
    <li aria-current="page">The Quiet Houses</li>
  </ol>
</nav>

<h1 class="page-title">The Quiet Houses</h1>
<p class="page-intro">
  The <a href="/star-rangers/lore/fellowship-of-light/">Fellowship of Light</a> has an older face than the Star Rangers: houses that watched the places where the world runs thin before there was an instrument to confirm one, and that call such a place by its older name, the <a href="/star-rangers/glossary/overfold/">Overfold</a>. They are working houses. Everyone in one has a trade, and the watch is carried beside it. This thread is told from inside them.
</p>
<p class="page-intro">
  Its first season is at Teach na Faire, the house of the watch, in the summer of 2836. The house has written a line for every night in a book older than the <a href="/star-rangers/lore/star-rangers-survey-corps/">Survey Corps</a>' register of the same place. On a midsummer morning an analyst of the Corps walks up the lane to say that the Survey has begun its last run of readings there, and asks the house for nothing but a chair. No case is opened and nobody is in the wrong. The season runs from that midsummer to the morning after the longest night, and is complete in seven episodes. The thread stands alone, and a reader needs nothing from any other.
</p>

{% set threadId = "quiet-houses" %}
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
  <p class="page-intro">This edition carries no chapters of this thread.</p>
{% endif %}
