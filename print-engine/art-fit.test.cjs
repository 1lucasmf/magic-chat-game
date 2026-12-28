const assert=require('node:assert/strict'),{geometry,target}=require('./art-fit.js');
for(const [sw,sh] of [[646,306],[472,448],[402,254],[740,1033],[1200,1200],[1500,600]]){
 for(const anchor of [0,50,100]){
  const [w,h]=target('classic',false),g=geometry(sw,sh,w,h,anchor,anchor);
  assert(g.x>=-1e-9&&g.y>=-1e-9);
  assert(g.x+g.dw<=w+1e-9&&g.y+g.dh<=h+1e-9);
  assert(Math.abs(g.dw/g.dh-sw/sh)<1e-9);
  assert(g.padding>=-1e-9&&g.padding<1);
  assert(Math.abs(g.dw-w)<1e-9||Math.abs(g.dh-h)<1e-9);
 }
}
assert.deepEqual(target('fullart',true),[730,1031]);
assert.deepEqual(target('exhibition',true),[756,1056]);
console.log('Geometry: 18 cases; original aspect ratio, no crop, full-window composition OK');
