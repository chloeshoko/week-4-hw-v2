<script>
  import { onMount } from 'svelte';

  const neighborhoods = [
    { name: 'Upper East Side', x: 57, y: 20, hue: 8 },
    { name: 'Lincoln Square', x: 50, y: 23, hue: 20 },
    { name: 'Hell\'s Kitchen', x: 45, y: 28, hue: 34 },
    { name: 'Central Park', x: 54, y: 28, hue: 48 },
    { name: 'Midtown', x: 49, y: 34, hue: 62 },
    { name: 'Chelsea', x: 47, y: 43, hue: 76 },
    { name: 'Gramercy', x: 52, y: 41, hue: 90 },
    { name: 'NoHo', x: 52, y: 47, hue: 106 },
    { name: 'Union Square', x: 50, y: 49, hue: 122 },
    { name: 'West Village', x: 46, y: 50, hue: 138 },
    { name: 'SoHo', x: 49, y: 54, hue: 154 },
    { name: 'East Village', x: 55, y: 51, hue: 170 },
    { name: 'Lower East Side', x: 56, y: 56, hue: 188 },
    { name: 'Financial District', x: 51, y: 63, hue: 206 },
    { name: 'Long Island City', x: 65, y: 39, hue: 224 },
    { name: 'Sunnyside/Woodside', x: 69, y: 34, hue: 240 },
    { name: 'Downtown Brooklyn', x: 60, y: 64, hue: 256 },
    { name: 'DUMBO', x: 58, y: 60, hue: 272 },
    { name: 'Prospect Heights', x: 64, y: 70, hue: 288 },
    { name: 'Greenwood', x: 61, y: 74, hue: 304 },
    { name: 'Williamsburg', x: 64, y: 58, hue: 320 },
    { name: 'Clason Point', x: 74, y: 18, hue: 336 },
    { name: 'Staten Island', x: 23, y: 79, hue: 350 }
  ];

  const neighborhoodToNtas = {
    'Upper East Side': ['Upper East Side-Carnegie Hill', 'Upper East Side-Lenox Hill-Roosevelt Island', 'Upper East Side-Yorkville'],
    'Lincoln Square': ['Upper West Side-Lincoln Square'],
    'Hell\'s Kitchen': ['Hell\'s Kitchen'],
    'Central Park': ['Central Park'],
    'Midtown': ['East Midtown-Turtle Bay', 'Midtown-Times Square'],
    'Chelsea': ['Chelsea-Hudson Yards'],
    'Gramercy': ['Gramercy'],
    'NoHo': ['Midtown South-Flatiron-Union Square'],
    'Union Square': ['Midtown South-Flatiron-Union Square'],
    'West Village': ['West Village'],
    'SoHo': ['SoHo-Little Italy-Hudson Square'],
    'East Village': ['East Village'],
    'Lower East Side': ['Lower East Side'],
    'Financial District': ['Financial District-Battery Park City'],
    'Long Island City': ['Long Island City-Hunters Point'],
    'Sunnyside/Woodside': ['Sunnyside', 'Woodside', 'Astoria (East)-Woodside (North)'],
    'Downtown Brooklyn': ['Downtown Brooklyn-DUMBO-Boerum Hill'],
    'DUMBO': ['Downtown Brooklyn-DUMBO-Boerum Hill'],
    'Prospect Heights': ['Prospect Heights'],
    'Greenwood': ['Green-Wood Cemetery'],
    'Williamsburg': ['Williamsburg', 'South Williamsburg', 'East Williamsburg'],
    'Clason Point': ['Soundview-Clason Point'],
    'Staten Island': ['St. George-New Brighton']
  };

  const boroughColors = {
    Manhattan: { fill: 'hsl(206 78% 83%)', stroke: 'hsl(206 50% 58%)' },
    Bronx: { fill: 'hsl(278 70% 86%)', stroke: 'hsl(278 38% 60%)' },
    Queens: { fill: 'hsl(146 60% 84%)', stroke: 'hsl(146 34% 52%)' },
    Brooklyn: { fill: 'hsl(32 88% 82%)', stroke: 'hsl(32 56% 55%)' },
    'Staten Island': { fill: 'hsl(356 78% 86%)', stroke: 'hsl(356 45% 60%)' }
  };

  let mapFeatures = $state([]);
  let markerPositions = $state({});

  const events = [
    {
      title: 'Revolutionary Spirits',
      date: 'March 14',
      neighborhood: 'Greenwood',
      venue: 'Green-Wood Cemetery + Fort Hamilton Distillery',
      description: 'Brooklyn boozy history talk, trolley tour of the cemetery, and whiskey tastings.'
    },
    {
      title: 'Star Spangled Sipper',
      date: 'March 24',
      neighborhood: 'Financial District',
      venue: 'Fraunces Tavern Museum',
      description: 'Happy hour history lesson on the U.S. flag with cocktails from Colonial America-era recipes.'
    },
    {
      title: 'Brazil-Themed Oscars Watch Party',
      date: 'March 15',
      neighborhood: 'Union Square',
      venue: 'Cinema Village',
      description: 'Pietra Parker performs with Fogo Azul and Naty De Ferrari, plus a best-dressed contest.'
    },
    {
      title: 'Signature Jazz',
      date: 'March 23',
      neighborhood: 'Hell\'s Kitchen',
      venue: 'Pershing Square Signature Center',
      description: 'Affordable monthly jazz night with a drink included; this show features Alexandra Ridout.'
    },
    {
      title: 'Bughouse',
      date: 'Through March 29',
      neighborhood: 'Union Square',
      venue: 'Vineyard Theater',
      description: 'Stage show inspired by Henry Darger, directed by Martha Clarke and starring John Kelly.'
    },
    {
      title: 'St. Pat\'s Parade for All',
      date: 'March 1',
      neighborhood: 'Sunnyside/Woodside',
      venue: 'Queens parade route',
      description: 'Inclusive St. Patrick\'s celebration returns at noon.'
    },
    {
      title: '40 Shades of Green',
      date: 'March 17',
      neighborhood: 'Long Island City',
      venue: 'New York Irish Center',
      description: 'Music, dancing, and Irish festivities from 3 p.m. to 6 p.m.'
    },
    {
      title: 'Century of Winds',
      date: 'March 13',
      neighborhood: 'Lincoln Square',
      venue: 'Alice Tully Hall at Lincoln Center',
      description: 'Chamber Music Society program featuring wind works by Strauss, Farrenc, and others.'
    },
    {
      title: 'Exit Above',
      date: 'March 5-7',
      neighborhood: 'NoHo',
      venue: 'NYU Skirball Center',
      description: 'Anne Teresa De Keersmaeker returns with a live-music dance performance.'
    },
    {
      title: 'Will Burkart Stand-Up',
      date: 'March 27',
      neighborhood: 'Gramercy',
      venue: 'Gramercy Theater',
      description: 'Wisecracking set from comic Will Burkart.'
    },
    {
      title: 'Stavros Halkias Stand-Up',
      date: 'March 28',
      neighborhood: 'Midtown',
      venue: 'Radio City Music Hall',
      description: 'Big-room stand-up show from Stavros Halkias.'
    },
    {
      title: 'New Colossus Festival',
      date: 'March 3-8',
      neighborhood: 'Lower East Side',
      venue: 'Multiple LES venues',
      description: 'Indie showcase with new acts from around the world, including Alien Chicks and Thesaurus Rex.'
    },
    {
      title: 'New Edition, Toni Braxton & Boyz II Men',
      date: 'March 14',
      neighborhood: 'Downtown Brooklyn',
      venue: 'Barclays Center',
      description: 'A major nostalgia-packed concert lineup.'
    },
    {
      title: 'NMIXX Concert',
      date: 'March 31',
      neighborhood: 'Downtown Brooklyn',
      venue: 'Brooklyn Paramount',
      description: 'Gen Z K-pop night to close out the month.'
    },
    {
      title: 'Buffy the Vampire Slayer Pilot Reading',
      date: 'March 10',
      neighborhood: 'DUMBO',
      venue: 'The Rat',
      description: 'Staged reading at a Brooklyn arts venue.'
    },
    {
      title: 'Vampire Time Travelers Screening',
      date: 'March 19',
      neighborhood: 'Williamsburg',
      venue: 'Nitehawk Cinema',
      description: 'A goth-friendly shot-on-video oddity from 1998.'
    },
    {
      title: 'Night in the Library',
      date: 'March 14',
      neighborhood: 'Prospect Heights',
      venue: 'Brooklyn Public Library, Central Branch',
      description: 'Free all-ages after-hours festival from 7 p.m. to 3:14 a.m. themed around the philosophy of mathematics.'
    },
    {
      title: 'Free Community Skating',
      date: 'March 20-22',
      neighborhood: 'Central Park',
      venue: 'Wollman Rink',
      description: 'Three days of free skating for the rink\'s 75th anniversary.'
    },
    {
      title: 'Jeopardy! Interactive',
      date: 'March 11 and 25',
      neighborhood: 'Staten Island',
      venue: 'Alamo Drafthouse',
      description: 'Compete from your phone or tablet against the audience for prizes.'
    },
    {
      title: 'remini, scent',
      date: 'Through March 8',
      neighborhood: 'SoHo',
      venue: 'Moonzescope',
      description: 'A 45-minute blindfolded sensory performance using touch, sound, and smell.'
    },
    {
      title: 'The World According to Sound',
      date: 'March 9',
      neighborhood: 'Union Square',
      venue: 'The New School University Center',
      description: '70-minute eye-mask listening experience; free with registration.'
    },
    {
      title: 'Mapplethorpe + Affordable Art Fair',
      date: 'Starts March 5 / March 18-22',
      neighborhood: 'Chelsea',
      venue: 'Gladstone Gallery + Starrett-Lehigh Building',
      description: 'Large-scale photography at Gladstone and budget-friendly collecting at the Affordable Art Fair.'
    },
    {
      title: 'Women\'s History Month Floral Workshop',
      date: 'March 17',
      neighborhood: 'Clason Point',
      venue: 'Clason\'s Point Library',
      description: 'Free workshop inspired by The Seven Husbands of Evelyn Hugo.'
    },
    {
      title: 'Shoah (Two-Day Presentation)',
      date: 'March 6-7 and 18-19',
      neighborhood: 'Upper East Side',
      venue: 'L’Alliance New York',
      description: 'Nine-and-a-half-hour Claude Lanzmann documentary shown over two days.'
    },
    {
      title: 'Mabou Mines Film Series',
      date: 'March 13-19',
      neighborhood: 'East Village',
      venue: 'Anthology Film Archives',
      description: 'Series includes a rare two-day screening of Lear ’87 Archive (Condensed).'
    },
    {
      title: 'Satantango (3 Parts)',
      date: 'March 28',
      neighborhood: 'Lincoln Square',
      venue: 'Film at Lincoln Center',
      description: 'Nearly eight-hour Bela Tarr film screened in three parts with intermissions.'
    },
    {
      title: 'Jasper Johns: Between the Clock and the Bed',
      date: 'Through March 14',
      neighborhood: 'Chelsea',
      venue: 'Gagosian',
      description: 'Crosshatch abstraction exhibition by Jasper Johns.'
    },
    {
      title: 'New York International Children\'s Film Festival',
      date: 'Through March 15',
      neighborhood: 'West Village',
      venue: 'IFC Center',
      description: 'Family-friendly film festival programming.'
    },
    {
      title: 'Just in Time (Final Jonathan Groff Performance)',
      date: 'March 29',
      neighborhood: 'Midtown',
      venue: 'Circle in the Square',
      description: 'Groff\'s final show as Bobby Darin in the Broadway musical.'
    }
  ];

  const allNeighborhoodsLabel = 'All neighborhoods';
  let selectedNeighborhood = $state('Union Square');

  const selectedEvents = $derived(
    selectedNeighborhood === allNeighborhoodsLabel
      ? events
      : events.filter((event) => event.neighborhood === selectedNeighborhood)
  );

  function selectNeighborhood(name) {
    selectedNeighborhood = name;
  }

  function selectFromFeature(feature) {
    if (!feature.appNeighborhoods || feature.appNeighborhoods.length === 0) {
      return;
    }

    if (feature.appNeighborhoods.includes(selectedNeighborhood)) {
      return;
    }

    selectedNeighborhood = feature.appNeighborhoods[0];
  }

  function flattenRings(coordinates, geometryType) {
    if (geometryType === 'Polygon') {
      return [coordinates];
    }

    if (geometryType === 'MultiPolygon') {
      return coordinates;
    }

    return [];
  }

  function ringToPath(ring, projectPoint) {
    return ring
      .map((point, index) => {
        const [x, y] = projectPoint(point);
        return `${index === 0 ? 'M' : 'L'} ${x.toFixed(2)} ${y.toFixed(2)}`;
      })
      .join(' ');
  }

  onMount(async () => {
    const response = await fetch('/data/nyc-neighborhoods.geojson');
    const geojson = await response.json();

    const sourceFeatures = geojson.features ?? [];
    let minLon = Infinity;
    let maxLon = -Infinity;
    let minLat = Infinity;
    let maxLat = -Infinity;

    for (const feature of sourceFeatures) {
      const polygons = flattenRings(feature.geometry.coordinates, feature.geometry.type);

      for (const polygon of polygons) {
        for (const ring of polygon) {
          for (const [lon, lat] of ring) {
            minLon = Math.min(minLon, lon);
            maxLon = Math.max(maxLon, lon);
            minLat = Math.min(minLat, lat);
            maxLat = Math.max(maxLat, lat);
          }
        }
      }
    }

    const lonSpan = maxLon - minLon;
    const latSpan = maxLat - minLat;
    const padding = 3;

    const projectPoint = ([lon, lat]) => {
      const x = padding + ((lon - minLon) / lonSpan) * (100 - padding * 2);
      const y = 100 - (padding + ((lat - minLat) / latSpan) * (100 - padding * 2));
      return [x, y];
    };

    const mappedFeatures = sourceFeatures.map((feature) => {
      const polygons = flattenRings(feature.geometry.coordinates, feature.geometry.type);
      const path = polygons
        .map((polygon) => polygon.map((ring) => `${ringToPath(ring, projectPoint)} Z`).join(' '))
        .join(' ');

      const projectedPoints = polygons
        .flatMap((polygon) => polygon)
        .flatMap((ring) => ring.map((point) => projectPoint(point)));

      return {
        ntaname: feature.properties.ntaname,
        boroname: feature.properties.boroname,
        appNeighborhoods: feature.properties.appNeighborhoods ?? [],
        path,
        projectedPoints
      };
    });

    const mappedMarkerPositions = {};
    for (const neighborhood of neighborhoods) {
      const ntaNames = neighborhoodToNtas[neighborhood.name] ?? [];
      const points = mappedFeatures
        .filter((feature) => ntaNames.includes(feature.ntaname))
        .flatMap((feature) => feature.projectedPoints);

      if (points.length > 0) {
        const sum = points.reduce(
          (accumulator, [x, y]) => {
            return { x: accumulator.x + x, y: accumulator.y + y };
          },
          { x: 0, y: 0 }
        );

        mappedMarkerPositions[neighborhood.name] = {
          x: sum.x / points.length,
          y: sum.y / points.length
        };
      }
    }

    mapFeatures = mappedFeatures;
    markerPositions = mappedMarkerPositions;
  });
</script>

<section class="nyc-guide" aria-labelledby="guide-title">
  <h2 id="guide-title">Pick a NYC neighborhood to see fun March events</h2>
  <p class="dek">Click a map marker to filter what’s happening nearby this month.</p>

  <div class="controls" role="group" aria-label="Neighborhood filters">
    <button
      type="button"
      class="filter"
      class:selected-filter={selectedNeighborhood === allNeighborhoodsLabel}
      onclick={() => selectNeighborhood(allNeighborhoodsLabel)}
    >
      All neighborhoods
    </button>
  </div>

  <div class="map-shell">
    <div class="map" role="img" aria-label="NYC neighborhood map with real boundaries and selectable markers">
      <svg viewBox="0 0 100 100" preserveAspectRatio="xMidYMid meet" aria-hidden="true">
        {#each mapFeatures as feature}
          {@const colors = boroughColors[feature.boroname] ?? { fill: 'var(--color-light-gray)', stroke: 'var(--color-border)' }}
          {@const isInteractive = feature.appNeighborhoods.length > 0}
          {#if isInteractive}
            <a
              href="#events-list"
              aria-label={`Show events in ${feature.appNeighborhoods[0]}`}
              onclick={(event) => {
                event.preventDefault();
                selectFromFeature(feature);
              }}
            >
              <path
                d={feature.path}
                class="neighborhood-shape"
                class:shape-interactive={isInteractive}
                class:shape-selected={feature.appNeighborhoods.includes(selectedNeighborhood)}
                style={`--shape-fill: ${colors.fill}; --shape-stroke: ${colors.stroke};`}
              />
            </a>
          {:else}
            <path
              d={feature.path}
              class="neighborhood-shape"
              class:shape-selected={feature.appNeighborhoods.includes(selectedNeighborhood)}
              style={`--shape-fill: ${colors.fill}; --shape-stroke: ${colors.stroke};`}
            />
          {/if}
        {/each}
      </svg>

      {#each neighborhoods as neighborhood}
        {@const markerPosition = markerPositions[neighborhood.name]}
        <button
          type="button"
          class="marker"
          class:selected={selectedNeighborhood === neighborhood.name}
          style={`left: ${markerPosition?.x ?? neighborhood.x}%; top: ${markerPosition?.y ?? neighborhood.y}%; --hue:${neighborhood.hue};`}
          onclick={() => selectNeighborhood(neighborhood.name)}
          aria-label={`Show events in ${neighborhood.name}`}
          title={neighborhood.name}
        >
          <span>{neighborhood.name}</span>
        </button>
      {/each}
    </div>
  </div>

  <section id="events-list" class="events" aria-live="polite">
    <h3>{selectedNeighborhood}: {selectedEvents.length} March event{selectedEvents.length === 1 ? '' : 's'}</h3>

    {#if selectedEvents.length === 0}
      <p class="empty">No events are listed for this neighborhood yet.</p>
    {:else}
      <ul>
        {#each selectedEvents as event}
          <li>
            <p class="event-date">{event.date}</p>
            <h4>{event.title}</h4>
            <p class="event-venue">{event.venue}</p>
            <p>{event.description}</p>
          </li>
        {/each}
      </ul>
    {/if}
  </section>
</section>

<style lang="scss">
  .nyc-guide {
    margin-top: var(--spacing-md);

    h2 {
      font-size: 1.75rem;
      margin-bottom: var(--spacing-xs);
    }
  }

  .dek {
    color: var(--color-medium-gray);
    margin-bottom: var(--spacing-md);
  }

  .map-shell {
    border: var(--border-width-thin) solid var(--color-border);
    border-radius: 0.5rem;
    padding: var(--spacing-sm);
    background: var(--color-light-gray);
    margin-bottom: var(--spacing-md);
  }

  .map {
    position: relative;
    width: 100%;
    aspect-ratio: 1.2 / 1;
    overflow: hidden;
  }

  svg {
    width: 100%;
    height: 100%;
    display: block;
  }

  .neighborhood-shape {
    fill: var(--shape-fill);
    stroke: var(--color-white);
    stroke-width: 0.26;
    vector-effect: non-scaling-stroke;
    transition: opacity 0.15s ease;
  }

  .shape-interactive {
    cursor: pointer;
  }

  .shape-selected {
    stroke: var(--shape-stroke);
    stroke-width: 0.52;
  }

  .controls {
    margin-bottom: var(--spacing-sm);
  }

  .filter {
    border: var(--border-width-thin) solid var(--color-border);
    background: var(--color-white);
    color: var(--color-dark);
    padding: 0.35rem 0.7rem;
    border-radius: 999px;
    font-size: var(--font-size-sm);
    cursor: pointer;
  }

  .selected-filter {
    background: var(--color-accent);
    border-color: var(--color-accent);
    color: var(--color-white);
  }

  .marker {
    position: absolute;
    transform: translate(-50%, -50%);
    border: none;
    border-radius: 999px;
    width: 0.9rem;
    height: 0.9rem;
    background: hsl(calc(var(--hue) * 1deg) 70% 45%);
    box-shadow: 0 0 0 2px var(--color-white);
    cursor: pointer;
    padding: 0;

    span {
      position: absolute;
      bottom: 135%;
      left: 50%;
      transform: translateX(-50%);
      white-space: nowrap;
      font-size: var(--font-size-xs);
      color: var(--color-dark);
      background: var(--color-white);
      padding: 0.1rem 0.35rem;
      border-radius: 0.25rem;
      border: var(--border-width-thin) solid var(--color-border);
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.15s ease;
      z-index: 2;
    }

    &:focus-visible {
      outline: 2px solid var(--color-dark);
      outline-offset: 2px;
    }

    &:hover span,
    &:focus-visible span {
      opacity: 1;
    }
  }

  .selected {
    width: 1.1rem;
    height: 1.1rem;
    box-shadow: 0 0 0 2px var(--color-white), 0 0 0 4px var(--color-dark);

    span {
      opacity: 1;
    }
  }

  .events {
    h3 {
      margin-bottom: var(--spacing-sm);
    }

    ul {
      list-style: none;
      padding: 0;
      margin: 0;
      display: grid;
      gap: var(--spacing-sm);
    }

    li {
      border: var(--border-width-thin) solid var(--color-border);
      border-left: var(--border-width-accent) solid var(--color-accent);
      padding: var(--spacing-sm);
      background: var(--color-white);
    }

    h4 {
      font-size: 1.1rem;
      margin-bottom: 0.35rem;
      font-family: var(--font-serif);
    }

    p {
      margin-bottom: 0.35rem;
    }
  }

  .event-date {
    font-size: var(--font-size-sm);
    text-transform: uppercase;
    letter-spacing: 0.02em;
    color: var(--color-medium-gray);
    margin-bottom: 0.35rem;
  }

  .event-venue {
    font-weight: 700;
  }

  .empty {
    border: var(--border-width-thin) dashed var(--color-border);
    padding: var(--spacing-sm);
    color: var(--color-medium-gray);
  }

  @media (max-width: 768px) {
    .marker span {
      font-size: 0.65rem;
    }
  }
</style>
