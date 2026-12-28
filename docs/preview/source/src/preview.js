// Only for the preview. None of this goes to the real site.
import D from './data.json';
import {play} from './opening.js';
import {say} from './say.js';
const $=s=>document.querySelector(s);
document.addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;const h=a.getAttribute('href');if(h==='#main')return;e.preventDefault();
  if(h==='#lessons')return scrollTo(0,0);
  if(h==='#run'&&location.protocol.startsWith('http'))return location.href='lesson/';
  const l=D.lessons.find(l=>'#'+l.id===h);say(`On the real site, this opens ${l?`"${l.t}"`:a.dataset.name||a.textContent}.`)});
$('#play').onclick=play;
$('#who').onclick=e=>{dispatchEvent(new Event('preview-half'));e.target.textContent=e.target.textContent==='See it halfway'?'See it as new':'See it halfway'};
