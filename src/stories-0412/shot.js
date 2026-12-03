const { chromium } = require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--allow-file-access-from-files']});
for(const f of fs.readdirSync('.').filter(f=>f.endsWith('.html'))){const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+process.cwd()+'/'+f);await p.waitForTimeout(500);await p.screenshot({path:f.replace('.html','.png')});await p.close();}
await b.close();})();
