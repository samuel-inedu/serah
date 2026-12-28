// Preview only: open the pages that are designed, and say where the other links would go.
import {say} from '../say.js';
export const links=open=>document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(!a||a.hash==='#main')return;e.preventDefault();
  if(open[a.hash]&&location.protocol.startsWith('http'))return location.href=open[a.hash];
  say(`On the real site, this opens ${a.dataset.name||a.textContent}.`)});
