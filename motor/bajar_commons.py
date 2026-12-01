import json,sys,time,urllib.request,urllib.parse
UA={"User-Agent":"SQCbot/0.1 (https://instagram.com/segunquiencuente)"}
for a in sys.argv[1:]:
    t,out=a.split("=>")
    for attempt in range(4):
        try:
            u="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",format="json",titles="File:"+t,prop="imageinfo",iiprop="url|extmetadata",iiurlwidth="1280",iiextmetadatafilter="LicenseShortName|Artist|DateTimeOriginal"))
            ii=list(json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))["query"]["pages"].values())[0]["imageinfo"][0]
            data=urllib.request.urlopen(urllib.request.Request(ii["thumburl"],headers=UA),timeout=60).read()
            open("img/"+out,"wb").write(data)
            m=ii["extmetadata"]; print("OK",out,len(data),m["LicenseShortName"]["value"],"|",ii["descriptionurl"]); break
        except Exception as e:
            print("retry",out,e); time.sleep(20)
    time.sleep(4)
