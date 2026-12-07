---
layout: base.njk
title: "The Archive Desk"
description: "A reading game outside the story: three claims from the record, four grades from the Survey Archive, and the desk's own grading to compare with yours."
---
{#- The desk shows only on an edition that carries every Codex entry it links to; the children's and young-adult tiers choose Codex pages one by one. -#}
{%- set deskNeeds = ["/codex/standing-claims/", "/codex/hall-of-quiet-instruments-dialogue/", "/codex/incident-report-001/", "/codex/maintenance-log-day-49-dock-seven/", "/codex/paper-galaxies-audit-dialogue/", "/codex/marked-absences/"] -%}
{%- set deskFound = [] -%}
{%- for entry in collections.codex %}{% if entry.url in deskNeeds %}{% set deskFound = (deskFound.push(entry.url), deskFound) %}{% endif %}{% endfor -%}
{% if deskFound.length == deskNeeds.length %}
<h1 class="page-title">The Archive Desk</h1>
<p class="page-intro">
  A reading game, set outside the story. Each case below is one claim the record holds, with the pages that bear on it. You grade how well the claim stands, then open the desk's grading and set the two side by side. Nothing is scored, timed or saved.
</p>
<p class="page-intro">
  The grades are Senior Archivist Sen's, from the working paper <a href="/star-rangers/codex/standing-claims/">Standing Claims</a>. That paper is a Codex entry, so the desk's grading is one archivist's account. It is worth weighing, and it is not the story's last word.
</p>


<h2>The question</h2>
<p>Sen sorts every claim with one question, and credits it to Principal Officer Strozzi, who puts it to every junior linguist:</p>
<blockquote>
  <p><em>what would have to be true for this to be wrong, and did you look.</em></p>
</blockquote>

<h2>The four grades</h2>
<dl>
  <dt>Verified</dt>
  <dd>“a claim whose rivals were named and tried and did not survive.”</dd>
  <dt>Consistent</dt>
  <dd>“a reading that fits the evidence while other readings, never tried, fit it equally.”</dd>
  <dt>Sole</dt>
  <dd>“a claim standing because nothing has been offered against it, which measures who has looked rather than what is true.”</dd>
  <dt>Carried</dt>
  <dd>“a holding that rests on the filer’s stated confidence rather than on a test, with the band written where a reader can see it.”</dd>
</dl>
<p>Sen is plain that “none of them is a reproach”: believing a claim on partial evidence is ordinary. The error the paper names is filing a claim one rung above what it has survived.</p>

<h2 id="case-1">Case 1: the Hall of Quiet Instruments</h2>
<p><strong>The claim.</strong> The archivist’s part in the recovered exchange from the Hall of Quiet Instruments is rightly attributed to Sen’s desk.</p>
<p><strong>The source.</strong> <a href="/star-rangers/codex/hall-of-quiet-instruments-dialogue/">Recovered Dialogue: Hall of Quiet Instruments</a>, and the archivist’s note at its end.</p>
<fieldset class="desk-grade">
  <legend>Your grade for case 1</legend>
  <label><input type="radio" name="grade-case-1" value="verified"> Verified</label>
  <label><input type="radio" name="grade-case-1" value="consistent"> Consistent</label>
  <label><input type="radio" name="grade-case-1" value="sole"> Sole</label>
  <label><input type="radio" name="grade-case-1" value="carried"> Carried</label>
</fieldset>
<details class="desk-reveal">
  <summary>The desk’s grading</summary>
  <p><strong>Carried.</strong> The attribution rests on a voiceprint match whose confidence is listed as provisional, written on the face of the entry. Sen: “It is the only one of the four that more reading cannot improve; it waits on a better instrument or a better roster.” <a href="/star-rangers/codex/standing-claims/#the-voice-in-the-hall-of-quiet-instruments-carried">The grading in full</a>.</p>
</details>

<h2 id="case-2">Case 2: the Dock Seven closure</h2>
<p><strong>The claim.</strong> The Day 47 closure of the Dock Seven chronometer discrepancy, as a calibration issue, was unsound.</p>
<p><strong>The sources.</strong> <a href="/star-rangers/codex/incident-report-001/">Incident Report 001</a>, which closed the matter on Day 47, and <a href="/star-rangers/codex/maintenance-log-day-49-dock-seven/">the Day 49 maintenance log extract</a>.</p>
<fieldset class="desk-grade">
  <legend>Your grade for case 2</legend>
  <label><input type="radio" name="grade-case-2" value="verified"> Verified</label>
  <label><input type="radio" name="grade-case-2" value="consistent"> Consistent</label>
  <label><input type="radio" name="grade-case-2" value="sole"> Sole</label>
  <label><input type="radio" name="grade-case-2" value="carried"> Carried</label>
</fieldset>
<details class="desk-reveal">
  <summary>The desk’s grading</summary>
  <p><strong>Verified.</strong> The closure set its own test: if the fault was calibration, the correction holds. It did not hold. Sen: “Two days later the discrepancy returned, and the maintenance extract recording its return is the earliest surviving proof that the determination was unsound.” <a href="/star-rangers/codex/standing-claims/#the-day-47-closure-reopened-verified">The grading in full</a>.</p>
</details>

<h2 id="case-3">Case 3: the title of a recovered fragment</h2>
<p><strong>The claim.</strong> The recovered fragment is rightly filed under the title <em>Paper Galaxies</em>.</p>
<p><strong>The source.</strong> <a href="/star-rangers/codex/paper-galaxies-audit-dialogue/">Recovered Dialogue: The Paper Galaxy Audit</a>.</p>
<fieldset class="desk-grade">
  <legend>Your grade for case 3</legend>
  <label><input type="radio" name="grade-case-3" value="verified"> Verified</label>
  <label><input type="radio" name="grade-case-3" value="consistent"> Consistent</label>
  <label><input type="radio" name="grade-case-3" value="sole"> Sole</label>
  <label><input type="radio" name="grade-case-3" value="carried"> Carried</label>
</fieldset>
<details class="desk-reveal">
  <summary>The desk’s grading</summary>
  <p><strong>Sole.</strong> Sen: “no one on the review desk has proposed another. That is a fact about the review desk.” The title stands because nothing has been offered against it, which tells you who has looked, not whether it is right. <a href="/star-rangers/codex/standing-claims/#the-title-paper-galaxies-sole">The grading in full</a>.</p>
</details>

<h2>More cases</h2>
<p>A case is added only when the record itself grades a claim. The desk writes no gradings of its own. Sen’s companion paper, <a href="/star-rangers/codex/marked-absences/">Marked Absences</a>, grades what the record lacks rather than what it holds.</p>

{% else %}
<h1 class="page-title">The Archive Desk</h1>
<p class="page-intro">This edition doesn't carry the Codex entries the Archive Desk reads from.</p>
{% endif %}
