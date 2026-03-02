<!--
@component
This is your page!
-->
<script>
  import ArticleHeader from '$lib/components/ArticleHeader.svelte';
  import NeighborhoodMapEvents from '$lib/components/NeighborhoodMapEvents.svelte';

  let headline = '27 Things to Do in New York City in March';
  let byline = 'Story originally published in the New York Times by Erik Piepenburg: https://www.nytimes.com/2026/03/01/arts/34-things-to-do-in-new-york-city-in-march.html  ';
  let pubDate = '2026-03-02';
</script>

<!-- This sets the page title in the browser tab -->
<svelte:head>
  <title>{headline} | NYCity News Service</title>
  <meta name="description" content="Explore NYC neighborhoods on a map and discover fun events happening in March." />
</svelte:head>

<div class="container">
  <ArticleHeader
    {headline}
    {byline}
    {pubDate}
  />
  <NeighborhoodMapEvents />

</div>

<style>
  /* Styles here only apply to this page */
  .container {
    padding: var(--spacing-lg) var(--spacing-md);
  }
</style>