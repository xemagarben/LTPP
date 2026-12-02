import greenfoot.*;  // (World, Actor, GreenfootImage, Greenfoot and MouseInfo)

public class Ballena extends Actor
{
    private GreenfootImage imagenOriginal = new GreenfootImage(getImage());
    private int presasComidas;

    private void crecer() {
        presasComidas++;
        double escala = 1.0 + 0.10 * presasComidas;
        
        GreenfootImage imagen = new GreenfootImage(imagenOriginal);
        int ancho = (int) Math.round(imagenOriginal.getWidth() * escala);
        int alto = (int) Math.round(imagenOriginal.getHeight() * escala);
        imagen.scale(ancho, alto);
        setImage(imagen);
    }
    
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
            crecer();
            getWorld().removeObject(worm);
        }
        
        Lobster lobster = (Lobster)getOneObjectAtOffset(0, 0, Lobster.class);
        if (lobster != null) {
            crecer();
            getWorld().removeObject(lobster);
        }
        
        Crab crab = (Crab)getOneObjectAtOffset(0, 0, Crab.class);
        if (crab != null) {
            getWorld().removeObject(crab);
            Greenfoot.playSound("lobser.mp3");
            getWorld().showText(
                "La Ballena se llena!", 
                getWorld().getWidth()/2, 
                getWorld().getHeight()/2
            );
            Greenfoot.stop();
        }
        
        getWorld().showText("" + presasComidas, getX(), getY());
    }
}
