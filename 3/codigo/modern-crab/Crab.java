import greenfoot.*;  // (World, Actor, GreenfootImage, Greenfoot and MouseInfo)

public class Crab extends Actor
{
    /**
     * Act - do whatever the Crab wants to do. This method is called whenever
     * the 'Act' or 'Run' button gets pressed in the environment.
     */
    int numOfWorms = 0;
    public void act() {
        getWorld().showText(null, getX(), getY());
        move(5);
        if (Greenfoot.isKeyDown("left")) turn(-3);
        if (Greenfoot.isKeyDown("right")) turn(3);
        Worm worm = (Worm)getOneObjectAtOffset(0, 0, Worm.class);
        if (worm != null) {
            numOfWorms++;
            
            CrabWorld mundo = (CrabWorld) getWorld();
            mundo.comerGusano(worm);
            
            Greenfoot.playSound("eating.wav");
        }
        getWorld().showText("" + numOfWorms, getX(), getY());
    }    
}
