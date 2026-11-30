// usage: node compose.js spec.json  -> spec: [{in,out,cx,cy,w,angle,opacity,color}]
const { chromium } = require('playwright'); const fs=require('fs'); const path=require('path');
(async()=>{
  const specs=JSON.parse(fs.readFileSync(process.argv[2]));
  const b=await chromium.launch(); const p=await b.newPage();
  const logo='data:image/png;base64,'+fs.readFileSync(path.join(__dirname,'logo_white.png')).toString('base64');
  for(const s of specs){
    const base='data:image/png;base64,'+fs.readFileSync(s.in).toString('base64');
    const out=await p.evaluate(async({base,logo,s})=>{
      const ld=src=>new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.src=src;});
      const bi=await ld(base), li=await ld(logo);
      // bbox of logo alpha
      const t=document.createElement('canvas');t.width=li.width;t.height=li.height;const tc=t.getContext('2d');tc.drawImage(li,0,0);
      const d=tc.getImageData(0,0,t.width,t.height).data;let x0=1e9,y0=1e9,x1=0,y1=0;
      for(let y=0;y<t.height;y+=2)for(let x=0;x<t.width;x+=2){if(d[(y*t.width+x)*4+3]>40){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y;}}
      const lw=x1-x0, lh=y1-y0;
      // tinted logo
      const g=document.createElement('canvas');g.width=lw;g.height=lh;const gc=g.getContext('2d');gc.drawImage(li,x0,y0,lw,lh,0,0,lw,lh);
      gc.globalCompositeOperation='source-in';gc.fillStyle=s.color;gc.fillRect(0,0,lw,lh);
      const c=document.createElement('canvas');c.width=bi.width;c.height=bi.height;const cc=c.getContext('2d');cc.drawImage(bi,0,0);
      const w=s.w, h=w*lh/lw;
      cc.save();cc.translate(s.cx,s.cy);cc.rotate(s.angle*Math.PI/180);if(s.skew)cc.transform(1,0,s.skew,1,0,0);cc.globalAlpha=s.opacity;
      cc.filter='blur('+(s.blur||0.35)+'px)';cc.drawImage(g,-w/2,-h/2,w,h);cc.restore();
      return c.toDataURL('image/png');
    },{base,logo,s});
    fs.writeFileSync(s.out, Buffer.from(out.split(',')[1],'base64')); console.log('wrote',s.out);
  }
  await b.close();
})();
