import greenfoot.*;  // (World, Actor, GreenfootImage, Greenfoot and MouseInfo)

public class Lobster extends Actor
{
    int numOfWorms = 0;
    public void act()
    {
        getWorld().showText(null, getX(), getY());
        
        move(4);
        if (Greenfoot.getRandomNumber(100) < 10)
            turn(Greenfoot.getRandomNumber(90)-45);
        if (getX() <= 5 || getX() >= getWorld().getWidth() - 5)
            turn(180);
        if (getY() <= 5 || getY() >= getWorld().getHeight() - 5)
            turn(180); 
            
        Worm worm = (Worm)getOneObjectAtOffset(0, 0, Worm.class);
        if (worm != null) {
            numOfWorms++;
            getWorld().removeObject(worm);
        }
        
        Crab crab = (Crab)getOneObjectAtOffset(0, 0, Crab.class);
        if (crab != null) {
            getWorld().removeObject(crab);
            Greenfoot.playSound("lobser.mp3");
            getWorld().showText(
                "Gana la Langosta", 
                getWorld().getWidth()/2, 
                getWorld().getHeight()/2
            );
            Greenfoot.stop();
        }
        
        getWorld().showText("" + numOfWorms, getX(), getY());
    }
}
