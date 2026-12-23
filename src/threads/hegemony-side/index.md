---
layout: base.njk
title: "The Hegemony's Side"
description: "The Hegemony's Side storyline thread — the record's present as the Cerebraun Hegemony's own officers meet it, beginning with a classifier posted to Halyx Relay Station to finish the standing reading on humans."
permalink: /threads/hegemony-side/
---
<nav class="chapter-breadcrumb" aria-label="Thread location">
  <ol class="breadcrumb" role="list">
    <li><a href="/star-rangers/threads/">Threads</a></li>
    <li aria-current="page">The Hegemony's Side</li>
  </ol>
</nav>

<h1 class="page-title">The Hegemony's Side</h1>
<p class="page-intro">
  The <a href="/star-rangers/lore/cerebraun-hegemony/">Cerebraun Hegemony</a> appears across the record as the other side of a desk: correct, slow, and heard through an instrument. This thread is told from that side. Its people think with nine centres and speak on two channels, and the humans they deal with read only one.
</p>
<p class="page-intro">
  Its first season, <em>The Humans File</em>, is set at <a href="/star-rangers/lore/halyx-relay-station/">Halyx Relay Station</a> in the late summer of 2829. A classifier of the Hegemony's survey service is posted there to finish the standing reading on humans, which has a first part that ends about three centuries back, and nothing under it. The thread stands alone, and a reader needs nothing from any other.
</p>

{% set threadId = "hegemony-side" %}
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
