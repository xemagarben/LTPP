import greenfoot.*;  // (World, Actor, GreenfootImage, Greenfoot and MouseInfo)
import java.util.Random;

public class CrabWorld extends World
{
    private static final long NANOS_POR_SEGUNDO = 1_000_000_000L;
    private static final int SEGUNDOS_EXTRA = 5;

    Random rn = new Random();
    
    int x = 640;
    int y = 640;
    int gusanos = 20;
    int tiempo = 120;
    
    private boolean relojIniciado;
    private long limite;
    private long nanosExtra;
    
    public void comerGusano(Worm worm) {
        // Guardamos el tiempo extra aparte para conservarlo desde el primer ciclo.
        if (worm.esEspecial()) {
            nanosExtra += SEGUNDOS_EXTRA * NANOS_POR_SEGUNDO;
        }
        removeObject(worm);
    }   
    
    public CrabWorld()
    {    
        super(640, 640, 1);
        
        Crab crab = new Crab();
        Lobster lobster = new Lobster();
        Ballena ballena = new Ballena();
        Worm[] worms = new Worm[gusanos];
        
        for (int i = 0; i < gusanos; i++){
            Worm worm = new Worm();
            worms[i] = worm;
            addObject(worms[i], rn.nextInt(10, x-10), rn.nextInt(10, y-20));
        }
        
        addObject(ballena, rn.nextInt(10, x-10), rn.nextInt(10, y-10));
        addObject(lobster, rn.nextInt(10, x-10), rn.nextInt(10, y-10));
        addObject(crab, x/2, y/2);
    }

    public void act() {
        if (!relojIniciado) {
            limite = System.nanoTime() + tiempo * NANOS_POR_SEGUNDO;
            relojIniciado = true;
        }

        long restante = Math.max(0L, limite + nanosExtra - System.nanoTime());
        
        long segundos = (restante + NANOS_POR_SEGUNDO - 1) / NANOS_POR_SEGUNDO;
        showText(segundos + " s", getWidth() / 2, 25);

        if (getObjects(Worm.class).isEmpty()) {
            terminarPartida("No queda nada que comer");
        } else if (restante == 0) {
            terminarPartida("Se acabó el tiempo");
        }
    }

    private void terminarPartida(String mensaje) {
        showText(mensaje, getWidth() / 2, getHeight() / 2);
        Greenfoot.stop();
    }
}
