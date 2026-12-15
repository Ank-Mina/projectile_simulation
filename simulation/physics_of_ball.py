def coordinates(u,theta,g,t):

    import math 

    angle=math.radians(theta)

    #resolving factor for the initial speed components
    ux = u * math.cos(angle)
    uy = u * math.sin(angle)


    x=ux*t # the horizontal component is always constant for a projectile
    y=uy*t-0.5*g*t**2
    return(x,y)


