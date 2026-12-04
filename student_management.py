
import java.util.Scanner;

class Student {
    String usn, name, branch;
    long phone;

    Student(String u, String n, String b, long p) {
        usn = u;
        name = n;
        branch = b;
        phone = p;
    }

    void display() {
        System.out.println(usn + "\t" + name + "\t" + branch + "\t" + phone);
    }
}

public class student {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.println("Enter number of students:");
        int N = sc.nextInt();

        Student[] s = new Student[N];

        for (int i = 0; i < N; i++) {
            System.out.println("Enter details of student " + (i + 1));

            System.out.println("Enter USN:");
            String u = sc.next();

            sc.nextLine(); // Clear input buffer

            System.out.println("Enter Name:");
            String n = sc.nextLine();

            System.out.println("Enter Branch:");
            String b = sc.next();

            System.out.println("Enter Phone Number:");
            long p = sc.nextLong();

            s[i] = new Student(u, n, b, p);
        }

        System.out.println("\nUSN\tName\tBranch\tPhone");

        for (int i = 0; i < N; i++) {
            s[i].display();
        }

        sc.close();
    }
}

