exec(open('lot1.py').read().split('def cadre')[0]); carte('r_33.png',-4,'plan_33c.jpg')
s=Image.open('lot3.jpg'); s.paste(Image.open('plan_33c.jpg').resize((280,498)),(11*280,498)); s.save('lot3.jpg',quality=92)
