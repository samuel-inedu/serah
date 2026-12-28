import {createRoot} from 'react-dom/client';
import Lesson from './Lesson.jsx';
import {say} from '../say.js';
import '../style.css';
import './lesson.css';

createRoot(document.querySelector('#app')).render(<Lesson/>);
// Preview only: links to pages that aren't designed yet say where they would go.
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(!a||a.hash==='#main')return;e.preventDefault();
  if(a.hash==='#lessons'&&location.protocol.startsWith('http'))return location.href='../';
  say(`On the real site, this opens ${a.dataset.name||a.textContent}.`)});
