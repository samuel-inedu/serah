import {createRoot} from 'react-dom/client';
import App from './App.jsx';
import {play} from './opening.js';
import './style.css';
import './preview.js';

createRoot(document.querySelector('#app')).render(<App/>);
document.fonts.ready.then(play);
