import java.util.*;
public class claculator {
  public static void main(String[]args)  {
    Scanner sc = new Scanner(System.in);
    float a= sc.nextFloat();
    float b= sc.nextFloat();
    char op= sc.next().charAt(0);
    float result;
    switch (op) {
        case '+':
            result = a + b;
            System.out.println(result);
            break;
        case '-':
            System.out.println("subtraction");
            result = a - b;
            System.out.println(result);
            break;
        case '*':
            System.out.println("multiplication");
            result = a * b;
            System.out.println(result);
            break;
        case '/':
            System.out.println("division");
            result = a / b;
            System.out.println(result);
            break;
        default:
            System.out.println("invalid operator");
    }
  }
}