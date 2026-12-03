const { chromium } = require('C:/Users/ishni/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs = require('fs');
const path = require('path');
const assert = require('assert/strict');
const root = __dirname;
const output = path.join(root, 'screenshots');
(async () => {
  const browser = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: true });
  const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  const report = { timestamp: new Date().toISOString(), browser: await browser.version(), viewport: {width:1440,height:1000}, scenarios: [], mobile: [], github: [] };
  const save = () => fs.writeFileSync(path.join(root,'logs','browser_results.json'),JSON.stringify(report,null,2));
  try {
    await page.goto('http://127.0.0.1:5179/',{waitUntil:'domcontentloaded',timeout:60000});
    await page.getByRole('button',{name:'Campus Checker',exact:true}).waitFor({timeout:60000});
    assert.equal(await page.getByRole('button',{name:'Campus Checker',exact:true}).getAttribute('aria-pressed'),'true');
    await page.getByRole('button',{name:'Common Contract Checker',exact:true}).click();
    const list = page.getByRole('heading',{name:'Existing Bookings — A101'}).locator('..').locator('ul');
    report.bookingsBefore = await list.innerText();
    const cases = [ ['T01','14:00','0',false,'INVALID_INTERVAL'], ['T02','14:00','120',false,'AVAILABLE'], ['T03','14:00','121',false,'DURATION_LIMIT'], ['T04','14:00','180',false,'DURATION_LIMIT'], ['T05','13:30','60',false,'OVERLAP'], ['T06','14:00','60',true,'ROOM_BLOCKED'], ['T07','14:00','60',false,'AVAILABLE'], ['T08','15:00','600',false,'INVALID_INTERVAL'] ];
    for(const [id,start,duration,blocked,expected] of cases){
      await page.getByLabel('Start Time',{exact:true}).fill(start);
      await page.getByLabel('Duration in minutes',{exact:true}).fill(duration);
      await page.getByLabel('Simulate blocked room',{exact:true}).setChecked(blocked);
      await page.getByRole('status',{name:'Availability decision',exact:true}).getByText(expected,{exact:true}).waitFor();
      const status=await page.getByRole('status',{name:'Availability decision',exact:true}).innerText();
      const message=await page.locator('#common-message').innerText();
      const bookings=await list.innerText();
      assert.equal(bookings,report.bookingsBefore);
      if(id==='T03') assert.equal(message,'Booking cannot be longer than 120 minutes. You requested 121 minutes; shorten it by 1 minute.');
      if(id==='T04') assert.match(message,/shorten it by 60 minutes\./);
      const screenshot=id+'_desktop.png';
      await page.screenshot({path:path.join(output,screenshot),fullPage:true});
      report.scenarios.push({id,start,duration,blocked,expected,observed:expected,message,status,bookingsUnchanged:true,screenshot,passed:true});save();
    }
    report.bookingsAfter=await list.innerText();
    for(const viewport of [{width:375,height:812},{width:320,height:740}]){
      await page.setViewportSize(viewport);
      const results=[];
      for(const [id,start,duration,blocked,expected] of cases){
        await page.getByLabel('Start Time',{exact:true}).fill(start);
        await page.getByLabel('Duration in minutes',{exact:true}).fill(duration);
        await page.getByLabel('Simulate blocked room',{exact:true}).setChecked(blocked);
        await page.getByRole('status',{name:'Availability decision',exact:true}).getByText(expected,{exact:true}).waitFor();
        assert.equal(await list.innerText(),report.bookingsBefore);
        const width=await page.evaluate(()=>({scroll:document.documentElement.scrollWidth,client:document.documentElement.clientWidth}));
        assert.ok(width.scroll<=width.client,JSON.stringify(width));
        results.push({id,reason:expected,noHorizontalOverflow:true});
        await page.screenshot({path:path.join(output,id+'_mobile_'+viewport.width+'.png'),fullPage:true});
      }
      await page.getByLabel('Duration in minutes',{exact:true}).fill('121');
      await page.getByLabel('Start Time',{exact:true}).fill('14:00');
      await page.getByLabel('Start Time',{exact:true}).focus();await page.keyboard.press('Tab');
      const tabToDuration=await page.getByLabel('Duration in minutes',{exact:true}).evaluate(e=>e===document.activeElement);
      assert.ok(tabToDuration);
      report.mobile.push({viewport,results,tabToDuration});save();
    }
    // Preserve the original Campus Checker features and state across mode changes.
    await page.setViewportSize({width:1440,height:1000});
    await page.getByRole('button',{name:'Campus Checker',exact:true}).click();
    await page.getByLabel('Number of attendees').fill('20');
    await page.getByLabel('Projector',{exact:true}).check();
    await page.getByRole('button',{name:/B220/}).click();
    await page.getByRole('button',{name:/Explain availability/}).click();
    await page.screenshot({path:path.join(output,'campus_desktop.png'),fullPage:true});
    await page.getByRole('button',{name:'Common Contract Checker',exact:true}).click();
    await page.getByRole('button',{name:'Campus Checker',exact:true}).click();
    assert.equal(await page.getByLabel('Number of attendees').inputValue(),'20');
    assert.ok(await page.getByLabel('Projector',{exact:true}).isChecked());
    assert.equal(await page.getByRole('button',{name:/B220/}).getAttribute('aria-pressed'),'true');
    report.campus={filtersAndSelectionRetained:true,explanationOpened:true};
    for(const vp of [{width:375,height:812},{width:320,height:740}]){
      await page.setViewportSize(vp);
      await page.screenshot({path:path.join(output,'campus_mobile_'+vp.width+'.png'),fullPage:true});
      assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=document.documentElement.clientWidth));
    }
    await page.reload({waitUntil:'networkidle'});
    assert.equal(await page.getByRole('button',{name:'Campus Checker',exact:true}).getAttribute('aria-pressed'),'true');
    report.campus.defaultAfterReload=true;
    report.pageErrors=errors;save();
    await page.setViewportSize({width:1440,height:1000});
    for(const [name,url] of [['github_pr1','https://github.com/Thecool01/software-week14-group-work/pull/1'],['github_pr2','https://github.com/Thecool01/software-week14-group-work/pull/2'],['github_issue3','https://github.com/Thecool01/software-week14-group-work/issues/3'],['github_issue4','https://github.com/Thecool01/software-week14-group-work/issues/4'],['github_history','https://github.com/Thecool01/software-week14-group-work/commits/main/']]){
      try{await page.goto(url,{waitUntil:'domcontentloaded',timeout:25000});await page.locator('main').waitFor({timeout:10000});await page.screenshot({path:path.join(output,name+'.png'),fullPage:false});report.github.push({name,url,title:await page.title(),captured:true});if(name==='github_pr2'){const review=page.locator('#pullrequestreview-6168914081');if(await review.count()){await review.scrollIntoViewIfNeeded();await page.screenshot({path:path.join(output,'github_pr2_approval.png'),fullPage:false});}}}
      catch(e){report.github.push({name,url,captured:false,error:String(e)});}save();
    }
  } catch(e){report.failure=String(e);save();throw e;} finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
