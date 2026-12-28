import {createRoot} from 'react-dom/client';
import Project from './Project.jsx';
import {links} from '../lesson/links.js';
import '../style.css';
import '../lesson/lesson.css';
import './project.css';

createRoot(document.querySelector('#app')).render(<Project/>);
links({'#lessons':'../','#run':'../lesson/'});
