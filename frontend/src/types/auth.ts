export type DjangoUser = {
  pk: number;
  email: string;
  first_name: string;
  last_name: string;
};

export type LoginResponse = {
  access: string;
  refresh: string;
  user: DjangoUser;
};

export type LoginCredentials = {
  email: string;
  password: string;
};