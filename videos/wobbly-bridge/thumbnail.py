import shutil,re,sys
src=open('/home/user/ahmad-bima/videos/wobbly-bridge/film2/scene.js').read()
i=src.index("window.renderAt = T0 =>")
V={'1':dict(cam='[2,13,30],[5,5.5,-7],46',sw=11,mouth='o',arms="{L:[-.2,-.93,1],R:[.2,-.93,-1]}",a='SHUT IN',b='2 DAYS!'),
   '2':dict(cam='[-7,15,22],[1,5,-8],50',sw=6,mouth='teeth',arms="{L:[-.2,-.93,1],R:[.2,-.93,-1]}",a='SHUT IN',b='2 DAYS!'),
   '3':dict(cam='[-2,11,20],[-4.5,5,-8],46',sw=-9,mouth='o',arms="{L:[-.2,-.93,1],R:[.2,-.93,-1]}",a='SHUT IN',b='2 DAYS!')}
for n,v in V.items():
    d=f'n{n}'; shutil.rmtree(d,ignore_errors=True); shutil.copytree('/home/user/ahmad-bima/videos/wobbly-bridge/film2',d)
    c,l,f=re.findall(r'\[.*?\]',v['cam'])[0],re.findall(r'\[.*?\]',v['cam'])[1],v['cam'].split(',')[-1]
    s=src[:i]+f"""
window.renderAt = T0 => {{ const t = 4.6; out.setTransform(1,0,0,1,0,0); setBridge({v['sw']}, t); cam.fov={f}; cam.up.set(.05,1,0); cam.position.set(...{c}); cam.lookAt(...{l}); cam.updateProjectionMatrix(); cam.updateMatrixWorld();
 const sc=sun.shadow.camera; sun.position.set(-34,33,16); sun.target.position.set(0,0,-6); sc.left=sc.bottom=-46; sc.right=sc.top=46; sc.near=1; sc.far=130; sc.updateProjectionMatrix(); hide(); extras(); hemi.intensity=1.9; mass(t, {{}}); live(t); shoot();
 out.filter='brightness(1.16) saturate(1.3) contrast(1.04)'; out.drawImage(R.domElement,0,0,VW,VH); out.filter='none';
 const o2=document.createElement('canvas'); o2.width=VW; o2.height=VH; const x=o2.getContext('2d'), K=1850; x.setTransform(K,0,0,K,540,3010);
 person(x, ENGINEER, {{ hip:[0,.03], arms:{v['arms']}, hands:'open', fright:.4, hat:.03, hatRot:-.08, tilt:.04, face:{{eyes:'wide',look:[.1,-.8],mouth:'{v['mouth']}',up:1.5,brow:.1}} }});
 const w=document.createElement('canvas'); w.width=VW; w.height=VH; const y=w.getContext('2d'); for(let a=0;a<48;a++) y.drawImage(o2,Math.cos(a/48*TAU)*15,Math.sin(a/48*TAU)*15); y.globalCompositeOperation='source-in'; y.fillStyle='#fff'; y.fillRect(0,0,VW,VH);
 out.shadowColor='rgba(0,0,0,.6)'; out.shadowBlur=50; out.drawImage(w,0,0); out.shadowColor='transparent'; out.shadowBlur=0; out.drawImage(o2,0,0);
 const T2=(s,yy,z,col)=>{{ out.save(); out.translate(540,yy); out.rotate(-.045); out.textAlign='center'; out.lineJoin='round'; out.font='900 '+z+'px Poppins'; while(out.measureText(s).width>930) {{ z-=5; out.font='900 '+z+'px Poppins'; }} out.strokeStyle='#140e14'; out.lineWidth=56; out.strokeText(s,0,10); out.fillStyle=col; out.fillText(s,0,0); out.restore(); }};
 T2('{v['a']}',310,250,'#fff'); T2('{v['b']}',540,270,'#ffd21f'); }};
"""
    open(d+'/scene.js','w').write(s)
