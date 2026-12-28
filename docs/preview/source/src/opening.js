const $=s=>document.querySelector(s);
// ---------- opening
const intro=$('#intro'),tiles=$('#tiles'),mark=$('#mark'),lock=$('#lock'),word=$('#word');
for(let k=0;k<9;k++){const t=document.createElement('i'),c=k%3,r=k/3|0,e=[0,32.92,67.08,100];t.style.cssText=`clip-path:inset(${e[r]}% ${100-e[c+1]}% ${100-e[r+1]}% ${e[c]}%);transform-origin:${c*50}% ${r*50}%`;mark.append(t)}
const still=matchMedia('(prefers-reduced-motion: reduce)'),OUT='cubic-bezier(.23,1,.32,1)',MOVE='cubic-bezier(.77,0,.175,1)',BEAT=[0,115,210,285,340];
let live=[],run=0;
const go=(el,f,duration,delay,easing)=>{const a=el.animate(f,{duration,delay,easing,fill:'both'});live.push(a);return a.finished.catch(()=>{})};
function finish(){run++;intro.hidden=true;intro.className='';live.forEach(a=>a.cancel());live=[];tiles.replaceChildren()}
function lay(){
  const w=innerWidth,h=innerHeight,size=Math.max(64,Math.min(150,Math.max(w,h)/9)),even=n=>Math.max(4,2*Math.round(n/2)),C=even(w/size),R=even(h*C/w),list=[];
  for(let r=0;r<R;r++)for(let c=0;c<C;c++){const x=Math.round(c*w/C),y=Math.round(r*h/R),t=document.createElement('i');
    t.style.cssText=`left:${x}px;top:${y}px;width:${Math.round((c+1)*w/C)-x+1}px;height:${Math.round((r+1)*h/R)-y+1}px`;list.push([t,Math.hypot(c-(C-1)/2,r-(R-1)/2)]);tiles.append(t)}
  const far=Math.max(...list.map(t=>t[1])),near=Math.min(...list.map(t=>t[1]));return list.map(([t,d])=>[t,(d-near)/(far-near)])}
export async function play(){
  finish();const me=run;scrollTo(0,0);intro.hidden=false;
  if(still.matches){await go(intro,[{opacity:1},{opacity:0}],300,1000,'ease');if(me===run)finish();return}
  const list=lay();intro.className='cut';
  [...mark.children].forEach((t,k)=>go(t,[{opacity:0,transform:'scale(.8)'},{opacity:1,transform:'none'}],420,200+BEAT[k%3+(k/3|0)],OUT));
  go(word,[{transform:'translateX(-105%)'},{transform:'none'}],560,600,OUT);
  go(lock,[{opacity:1,transform:'none'},{opacity:0,transform:'translateY(-12px)'}],300,1600,OUT);
  await Promise.all(list.map(([t,d])=>go(t,[{transform:'none',borderRadius:'0'},{transform:'scale(0)',borderRadius:'9%'}],560,1740+d*400,MOVE)));
  if(me===run)finish()}
intro.onclick=finish;addEventListener('keydown',()=>{if(!intro.hidden)finish()});let W=innerWidth;addEventListener('resize',()=>{if(innerWidth!==W){W=innerWidth;if(!intro.hidden)finish()}});
