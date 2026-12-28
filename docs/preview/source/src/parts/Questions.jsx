import D from '../data.json';
import Icon from './Icon.jsx';

const n=D.lessons.length,hours=D.mins.map(m=>Math.round(m/60)).join(' to ');
const ASKS=[
  ['Is it really free?',"Yes. There's nothing to pay, and you don't need an account to learn."],
  ['Do I need to know anything first?','No. Each idea starts with something from everyday life, and then you see it in code. If you already code, answer three quick questions and go straight to the project.'],
  ['Can I learn on my phone?',"Yes. Serah runs in your browser, so there's nothing to install."],
  ['How long will it take?',`Plan for about ${hours} hours for the ${n} lessons and ${n} projects that are open now. The time on each card is for the lesson, and its project takes extra. It's a guide, not a deadline.`],
  ['Will I get a certificate?',"No. You'll have projects you built yourself, and you can show how each one works."],
  ['Will this get me a job?',"Nobody can promise you that. What you'll have is real work that you can open, explain and change in front of someone."]];

export default function Questions(){
  return <section className="in" aria-labelledby="asks"><div className="t"><h2 id="asks">Common questions</h2></div>
    <div className="asks">{ASKS.map(([q,a])=><details key={q}><summary>{q}<Icon k="down"/></summary><p>{a}</p></details>)}</div></section>;
}
