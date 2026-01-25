import { Entity, PrimaryGeneratedColumn, Column, ManyToOne, CreateDateColumn, UpdateDateColumn } from 'typeorm';
import { User } from '../users/user.entity';

export enum PlateType {
  WHITE = 'WHITE', // Private
  BLACK = 'BLACK', // Commercial (Yellow text on Black)
}

export enum PermitStatus {
  PENDING = 'PENDING',
  ACTIVE = 'ACTIVE',
  EXPIRED = 'EXPIRED',
}

@Entity()
export class Vehicle {
  @PrimaryGeneratedColumn('uuid')
  id: string;

  @Column()
  make: string;

  @Column()
  model: string;

  @Column({ unique: true })
  registrationNumber: string;

  @Column({
    type: 'enum',
    enum: PlateType,
    default: PlateType.WHITE,
  })
  plateType: PlateType;

  @Column({
    type: 'enum',
    enum: PermitStatus,
    default: PermitStatus.PENDING,
  })
  permitStatus: PermitStatus;

  @ManyToOne(() => User)
  owner: User;

  @Column()
  ownerId: string;

  @Column({ default: false })
  isAvailable: boolean;

  @CreateDateColumn()
  createdAt: Date;

  @UpdateDateColumn()
  updatedAt: Date;
}
