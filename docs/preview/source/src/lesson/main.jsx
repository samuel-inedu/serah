import {createRoot} from 'react-dom/client';
import Lesson from './Lesson.jsx';
import {links} from './links.js';
import '../style.css';
import './lesson.css';

createRoot(document.querySelector('#app')).render(<Lesson/>);
links({'#lessons':'../','#project-board':'../project/'});
