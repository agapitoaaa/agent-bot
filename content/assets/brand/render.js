const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:800,height:800},deviceScaleFactor:1});
await p.setContent('<body style="margin:0">'+fs.readFileSync('profile.svg','utf8')+'</body>');
await p.screenshot({path:'profile.png',clip:{x:0,y:0,width:800,height:800}});
await p.setContent('<body style="margin:0;background:#fff"><div style="width:800px;height:800px;border-radius:50%;overflow:hidden">'+fs.readFileSync('profile.svg','utf8')+'</div></body>');
await p.screenshot({path:'profile_round_preview.png',clip:{x:0,y:0,width:800,height:800}});await b.close()})()
