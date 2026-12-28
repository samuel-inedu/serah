import Icon from './Icon.jsx';

const LINKS=[['lessons','Lessons','learn'],['projects','Projects','build'],['terminal','Terminal','term'],['words','Words','words'],['share','Share','share']];
const Links=({at='lessons'})=>LINKS.map(([id,name,icon])=><li key={id}><a href={'#'+id} aria-current={id===at?'page':undefined}><Icon k={id===at&&id==='lessons'?'learnon':icon}/>{name}</a></li>);

export function Theme({dark,setDark,className=''}){return <button className={'round press '+className} aria-label="Dark mode" aria-pressed={dark} onClick={()=>setDark(!dark)}><Icon k={dark?'moon':'sun'}/></button>}
export function Ask({className=''}){return <a className={'round press news '+className} href="#ask" data-name="a quick question from a lesson you finished" aria-label="A quick question from a lesson you finished"><Icon k="ask"/></a>}

export function TopBar({dark,setDark,done,at}){
  return <header className="bar"><div>
    <a className="brand" href="#lessons" aria-label="Serah, front page"><span className="logo"/><span className="name">Serah</span></a>
    <nav aria-label="Main"><ul className="pill"><Links at={at}/></ul></nav>
    <div className="right">{done>0&&<Ask/>}<Theme dark={dark} setDark={setDark}/></div>
  </div></header>;
}
export function BottomBar(){return <nav className="tab" aria-label="Main"><ul><Links/></ul></nav>}
