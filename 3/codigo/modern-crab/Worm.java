import greenfoot.*;  // (World, Actor, GreenfootImage, Greenfoot and MouseInfo)
import java.util.Random;

public class Worm extends Actor
{
    private boolean especial;
    private int dir = 1;
    private int vel = 1;
    
    Random rn = new Random();
    
    public Worm() {
        especial = rn.nextInt(3) == 0;
        if (rn.nextInt(2) == 0) {
            dir = -1;
        }
    }
    
    public boolean esEspecial() {
        return especial;
    }

    public void act()
    {
        if (isAtEdge()) {
            if (especial /*&& rn.nextInt(3) == 0*/)turn(31);
            dir *= -1;
        }
        
        move(vel*dir);
    }
}
