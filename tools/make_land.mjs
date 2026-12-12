// Regenerates land.txt. Needs: npm i world-atlas topojson-client d3-geo (in a scratch dir), then run from there.
import {readFileSync,writeFileSync} from 'fs';
import {feature} from 'topojson-client';
import {geoPath,geoEquirectangular} from 'd3-geo';
const topo=JSON.parse(readFileSync('node_modules/world-atlas/land-110m.json'));
const land=feature(topo,topo.objects.land);
const k=1000/(2*Math.PI);
const proj=geoEquirectangular().scale(k).translate([500,84/360*1000]);
const p=geoPath(proj).digits?geoPath(proj).digits(1):geoPath(proj);
const d=geoPath(proj).digits(1)(land);
writeFileSync(new URL('./land.txt',import.meta.url).pathname,d);
console.log(d.length);
