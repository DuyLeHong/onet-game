(async()=>{
const sl=ms=>new Promise(r=>setTimeout(r,ms));
const waitFor=async(fn,ms=8000)=>{const t=Date.now();while(Date.now()-t<ms){const v=fn();if(v)return v;await sl(250)}return null};
const btnTxt=(re)=>[...document.querySelectorAll('ytcp-button')].find(b=>b.offsetParent && re.test(b.innerText.trim()));
const CDN='https://cdn.jsdelivr.net/gh/DuyLeHong/onet-game@b54d4d352b595da3eee9984409e58114408af5f6/';
window.__M=window.__M||await (await fetch('https://cdn.jsdelivr.net/gh/DuyLeHong/onet-game@6ab63740b4e32c0e96de32bc0dae3b89591ba033/meta.json')).json();
window.__srt=async(name)=>{const t=await (await fetch(CDN+'srt/'+name+'.srt')).text(); window.__nextFile=new File([t],name+'.srt',{type:'application/x-subrip'}); return t.length};
if(!window.__hooked){const orig=HTMLInputElement.prototype.click; HTMLInputElement.prototype.click=function(){ if(this.type==='file' && window.__nextFile){const dt=new DataTransfer(); dt.items.add(window.__nextFile); this.files=dt.files; window.__nextFile=null; this.dispatchEvent(new Event('change',{bubbles:true})); return;} return orig.call(this)}; window.__hooked=true;}
window.__dlg=()=>[...document.querySelectorAll('ytcp-dialog')].find(d=>d.offsetParent && d.querySelector('#language-details-text-button-subtitles'));
window.__fill=(code,kind)=>{const dlg=window.__dlg(); const m=window.__M[code]; const tb=[...dlg.querySelectorAll('#textbox')]; const set=(el,txt)=>{el.focus(); document.execCommand('selectAll'); document.execCommand('insertText',false,txt)}; set(tb[0], kind==='w'?m.tw:m.ts); set(tb[1], kind==='w'?m.dw:m.ds);};
window.__cleanup=async()=>{for(let k=0;k<4;k++){const ds=[...document.querySelectorAll('ytcp-dialog')].filter(d=>d.offsetParent&&d.innerText.trim()); if(!ds.length) break; const disc=btnTxt(/Huỷ thay đổi|Hủy thay đổi|Loại bỏ/); if(disc){disc.click(); await sl(1200); continue} const d=ds[ds.length-1]; const c=d.querySelector('#close-button, [aria-label="Đóng"], #close-icon-button'); if(c){c.click()} else document.body.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true})); await sl(1500)} await sl(500)};
const doLang=async(code,kind)=>{
  const add=await waitFor(()=>btnTxt(/^Thêm ngôn ngữ$/)); if(!add) throw 'no add btn'; add.click(); await sl(700);
  const it=await waitFor(()=>document.querySelector(`tp-yt-paper-item[test-id="${code}"]`)); if(!it) throw 'no item '+code;
  if(it.getAttribute('aria-disabled')==='true'){document.body.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true})); await sl(600); return 'already'}
  it.scrollIntoView({block:'center'}); await sl(200); it.click();
  const dlg=await waitFor(()=>window.__dlg()); if(!dlg) throw 'no dlg';
  await sl(800); window.__fill(code,kind); await sl(500);
  dlg.querySelector('#language-details-text-button-subtitles').click();
  const save=await waitFor(()=>btnTxt(/Lưu nội dung thay đổi/),4000); if(save) save.click();
  const ch=await waitFor(()=>{const e=document.querySelector('#choose-upload-file');return e&&e.offsetParent?e:null},10000); if(!ch) throw 'no choose';
  await window.__srt((kind==='w'?'wide_':'short_')+window.__M[code].src); ch.click();
  const cont=await waitFor(()=>btnTxt(/^Tiếp tục$/)); if(!cont) throw 'no cont'; cont.click();
  const pub=await waitFor(()=>{const b=document.querySelector('ytcp-button#publish-button');return b&&b.offsetParent&&b.getAttribute('aria-disabled')!=='true'?b:null},10000); if(!pub) throw 'no pub';
  await sl(1500); pub.click();
  await waitFor(()=>!document.querySelector('ytcp-button#publish-button')?.offsetParent,15000); await sl(2000);
  return 'ok';
};
window.__runAll=async(kind,codes)=>{const token=Math.random(); window.__token=token; window.__log=[]; for(const c of codes){if(window.__token!==token){window.__log.push('SUPERSEDED');return} try{const r=await doLang(c,kind);window.__log.push(c+':'+r)}catch(e){window.__log.push(c+':ERR '+e); await window.__cleanup()}} window.__log.push('DONE')};
})();
