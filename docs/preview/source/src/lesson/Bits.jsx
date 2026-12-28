import SITE from '../icons.json';
import OWN from './icons.json';

export function Icon({k}){return <svg viewBox="0 0 256 256" aria-hidden="true"><path d={OWN[k]||SITE[k]}/></svg>}
// The lesson files mark code with backticks. React keeps the text safe, so none of it can become part of the page.
export function Rich({children}){return children.split('`').map((t,i)=>i%2?<code key={i}>{t}</code>:t)}
export const range=([a,b])=>`${a} to ${b} minutes`;
