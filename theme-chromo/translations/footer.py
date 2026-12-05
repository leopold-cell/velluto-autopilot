import json,sys
P='section.sections/footer-group.json.'
K={'about':(P+'media_blocks_RMNmi7.image_with_text_miyfLH.title:2cbxuq5ajegen','213fafa0abb27712c9c134d2cb0c5b3994b895f44d01c53fd27eee84e66004d5'),
'more':(P+'media_blocks_RMNmi7.image_with_text_miyfLH.link_text:br14vbuiletp','9c8b41e90c0a7564fc2970f441613663d6a79405d66e7136e320918d89974fd2'),
'glasses':(P+'media_blocks_RMNmi7.image_with_text_6Y8bbF.title:24eb88dunhxmp','e1ce0c7738ef5b99f7ec4610a5179ddf67332c8855c9c86824fb1980b033fb51'),
'ourcomm':(P+'media_blocks_RMNmi7.image_with_text_AhypKN.title:dkvqfr0vdl05','47ff4bf84e78de73691f661790ede7b38259e9caf3c58b485b48502d7beacb52'),
'abouttitle':(P+'footer.text.title:3hca0r9ywms7n','213fafa0abb27712c9c134d2cb0c5b3994b895f44d01c53fd27eee84e66004d5'),
'aboutbody':(P+'footer.text.content:3mqyzudq5jy56','6857e5c07d109c90b07877f32dd60534e91558718ab023ab33f3fc3f70532f72'),
'nlt':(P+'footer.newsletter.title:hjlyud4fra3j','e20a50ccdcc8dcc0cf5e29085efb83e343e6d5dce6e9c5080ff260e4812e8270'),
'nlc':(P+'footer.newsletter.content:19uix0raxjrpy','c10375ec4b80246b5c2356d0505a632850199b145c049dffcb97f2006243e96c'),
'nld':(P+'footer.newsletter.disclaimer_text:2dqx2hj9lduu6','3ef0a689b805443b63d431f5eb09050c7f258231b9ff3448f7f393f8f41ec5e6')}
out=[];loc=None
for line in open('footer_tr.txt'):
    line=line.rstrip('\n')
    if not line: continue
    if line.startswith('@'): loc=line[1:]; continue
    k,v=line.split('|',1)
    if k in K: out.append({'locale':loc,'key':K[k][0],'translatableContentDigest':K[k][1],'value':v})
print(len(out),file=sys.stderr)
print(json.dumps({'x':out},ensure_ascii=False,separators=(',',':')))
