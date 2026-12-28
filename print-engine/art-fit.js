/* Engine 1.3 — uncropped art-window composition. Original art assets are immutable. */
(function(root){
'use strict';
const clamp=(n,a,b)=>Math.max(a,Math.min(b,n));
function geometry(sw,sh,w,h,ax=50,ay=50){
  if(![sw,sh,w,h].every(x=>Number.isFinite(x)&&x>0))throw new Error('Dimensões de arte inválidas');
  const scale=Math.min(w/sw,h/sh),dw=sw*scale,dh=sh*scale;
  return {x:(w-dw)*clamp(ax,0,100)/100,y:(h-dh)*clamp(ay,0,100)/100,dw,dh,padding:1-dw*dh/(w*h)};
}
function target(finish,portrait){
  if(finish==='exhibition')return [756,1056];
  if(finish==='fullart'&&portrait)return [730,1031];
  return [760,462];
}
const cache=new Map();
function read(src){return new Promise((resolve,reject)=>{const i=new Image();i.onload=()=>resolve(i);i.onerror=()=>reject(new Error('Arte não carregada'));i.src=src})}
/* Reflect only the outermost texture into the reserved margins; never enlarge or
   crop the focal artwork. The original remains untouched. */
function compose(im,w,h,ax,ay){
  const {x,y,dw,dh,padding}=geometry(im.naturalWidth,im.naturalHeight,w,h,ax,ay);
  let c=document.createElement('canvas');c.width=w;c.height=h;
  const ctx=c.getContext('2d',{alpha:false});ctx.imageSmoothingQuality='high';
  const sw=im.naturalWidth,sh=im.naturalHeight;
  const left=x,right=w-x-dw,top=y,bottom=h-y-dh;
  const edge=(side,gap)=>{
    if(gap<.01)return;
    const horizontal=side==='left'||side==='right',extent=horizontal?dw:dh,
      srcExtent=horizontal?sw:sh;
    const strip=Math.min(srcExtent*.19,Math.max(1,gap*srcExtent/extent));
    ctx.save();
    if(side==='left'){ctx.translate(x,y);ctx.scale(-1,1);ctx.drawImage(im,0,0,strip,sh,0,0,gap,dh)}
    if(side==='right'){ctx.translate(x+dw,y);ctx.scale(-1,1);ctx.drawImage(im,sw-strip,0,strip,sh,-gap,0,gap,dh)}
    if(side==='top'){ctx.translate(x,y);ctx.scale(1,-1);ctx.drawImage(im,0,0,sw,strip,0,0,dw,gap)}
    if(side==='bottom'){ctx.translate(x,y+dh);ctx.scale(1,-1);ctx.drawImage(im,0,sh-strip,sw,strip,0,-gap,dw,gap)}
    ctx.restore();
  };
  ctx.fillStyle='#242927';ctx.fillRect(0,0,w,h);
  edge('left',left);edge('right',right);edge('top',top);edge('bottom',bottom);
  // The center is drawn last at a single uniform scale, exactly once.
  ctx.drawImage(im,x,y,dw,dh);
  return {url:c.toDataURL('image/webp',.96),padding};
}
function render(src,finish,ax=50,ay=50){
  const key=[src,finish,ax,ay].join('|');
  if(!cache.has(key)){
    const promise=read(src).then(im=>{
      const portrait=im.naturalWidth<im.naturalHeight*.95,[w,h]=target(finish,portrait);
      return {...compose(im,w,h,ax,ay),portrait,width:im.naturalWidth,height:im.naturalHeight};
    }).catch(e=>{cache.delete(key);throw e});
    cache.set(key,promise);
    // Cap retained work as edits are adjusted repeatedly.
    if(cache.size>360)cache.delete(cache.keys().next().value);
  }
  return cache.get(key);
}
const api={geometry,target,render};if(typeof module!=='undefined'&&module.exports)module.exports=api;else root.ART_FIT=api;
})(typeof window!=='undefined'?window:globalThis);
